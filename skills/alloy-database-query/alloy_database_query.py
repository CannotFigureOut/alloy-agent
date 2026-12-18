"""铝合金结构化数据库只读查询 Skill。

设计目标：让宿主大模型在**一次**调用中拿到正确结果。

- ``query``   : 规范化查询规格（推荐）。九类意图由本模块编译为 SQL，
                 不依赖模型手写 SQL，因此不会出现视图/牌号/温度口径错误。
- ``question``: 中文自然语言问题。本地规则路由器解析为同一份规格。
- ``sql``     : 已生成好的单条只读 SELECT。执行前做白名单校验（表/函数/单语句），
                 执行中通过 authorizer + query_only + 超时熔断保证只读。

所有模式都会附带：数值、样本数、出处证据、数据边界与口径告警。
"""

from __future__ import annotations

import asyncio
import difflib
import hashlib
import json
import os
import re
import sqlite3
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent
REPO_ROOT = SKILL_DIR.parents[1]
DATA_DIR = REPO_ROOT / "data"
SKILL_ID = "alloy-database-query"
SCHEMA_VERSION = "1.0"
DB_FILENAME = "alloy.db"

MAX_ROWS_DEFAULT = 200
MAX_ROWS_LIMIT = 500
STATEMENT_SECONDS = 5.0
MAX_VM_STEPS = 40_000_000

METRICS = ("抗拉强度", "屈服强度", "伸长率")
PROPERTY_NAMES = ("抗拉强度", "屈服强度", "伸长率", "抗压强度", "硬度")

ALLOWED_TABLES = {
    "documents",
    "samples",
    "properties",
    "facts",
    "meta_边界",
    "meta_排除",
    "meta_温度待确认",
    "v_性能",
    "v_性能_室温",
    "v_性能_高温",
    "v_性能_可用",
    "v_成分",
    "v_工艺",
}

ALLOWED_FUNCTIONS = {
    "abs", "avg", "cast", "coalesce", "count", "glob", "group_concat", "ifnull",
    "length", "like", "lower", "max", "min", "nullif", "printf", "round", "sum",
    "total", "trim", "upper",
}

WRITE_KEYWORDS = re.compile(
    r"\b(insert|update|delete|drop|alter|create|replace|attach|detach|pragma|"
    r"vacuum|reindex|analyze|begin|commit|rollback|savepoint|release|trigger|"
    r"into|transaction)\b",
    re.IGNORECASE,
)

FORBIDDEN_OBJECTS = ("sqlite_master", "sqlite_schema", "sqlite_temp_master")

BRAND_MATCH_VALUES = ("prefix", "family", "exact")
GROUP_COLUMNS = {
    "state": "状态",
    "temperature": "测试温度",
    "unit": "单位",
    "brand": "材料",
    "alloy_type": "铝合金类型",
    "material": "材料",
}

PROCESS_ALIASES = {
    "最终人工时效保温温度": ("时效温度", "人工时效温度", "时效保温温度", "时效制度温度"),
    "最终人工时效保温时间": ("时效时间", "时效保温时间", "人工时效时间"),
    "固溶保温温度": ("固溶温度", "固溶处理温度"),
    "固溶保温时间": ("固溶时间", "固溶处理时间"),
    "均匀化保温温度": ("均匀化温度",),
    "均匀化保温时间": ("均匀化时间",),
    "退火保温温度": ("退火温度",),
    "退火保温时间": ("退火时间",),
    "预时效保温温度": ("预时效温度",),
    "预时效保温时间": ("预时效时间",),
    "基板预热温度": ("预热温度",),
    "铝液温度": ("浇注温度",),
    "激光扫描速度": ("扫描速度",),
    "铺粉层厚": ("层厚", "铺粉厚度"),
    "激光光斑直径": ("光斑直径",),
    "搅拌工具转速": ("搅拌转速", "搅拌头转速"),
    "搅拌工具行进速度": ("焊接速度", "搅拌行进速度"),
    "体积能量密度": ("能量密度",),
}

PROPERTY_ALIASES = {
    "抗拉强度": ("抗拉", "拉伸强度", "抗拉强度"),
    "屈服强度": ("屈服", "屈服强度"),
    "伸长率": ("延伸率", "伸长率", "伸长"),
    "抗压强度": ("抗压", "抗压强度"),
    "硬度": ("硬度",),
}

ELEMENT_ALIASES = {
    "Si": ("硅",), "Mg": ("镁",), "Cu": ("铜",), "Zn": ("锌",),
    "Fe": ("铁",), "Mn": ("锰",), "Ti": ("钛",), "Cr": ("铬",),
    "Zr": ("锆",), "Ni": ("镍",), "Sc": ("钪",), "Ag": ("银",),
    "Sn": ("锡",), "Ca": ("钙",), "Na": ("钠",), "Pb": ("铅",),
}

CN_NUMBERS = {"一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5,
              "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}


class QueryError(Exception):
    """带机器可读错误码和修复提示的查询异常。"""

    def __init__(self, code: str, message: str, hint: str | None = None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.hint = hint


# --------------------------------------------------------------------------
# 数据库定位与数据字典
# --------------------------------------------------------------------------

def _local_settings() -> dict:
    path = SKILL_DIR / "connection.local.json"
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise QueryError("ConfigInvalid", f"connection.local.json 无法解析：{exc}") from exc
    return data if isinstance(data, dict) else {}


def resolve_database() -> Path:
    settings = _local_settings()
    candidates: list[Path] = []
    for value in (os.environ.get("ALLOY_QUERY_DB"), settings.get("db_path")):
        if value:
            path = Path(value).expanduser()
            if not path.is_absolute():
                path = SKILL_DIR / path
            candidates.append(path)
    candidates.append(DATA_DIR / DB_FILENAME)
    for path in candidates:
        if path.is_file():
            return path.resolve()
    raise QueryError(
        "DatabaseNotFound",
        f"未找到 alloy.db。请把数据库放到 {DATA_DIR / DB_FILENAME}，"
        "或在 connection.local.json 配置 db_path，或设置环境变量 ALLOY_QUERY_DB。",
    )


def _connect(path: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=5)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA query_only=ON")
    connection.execute("PRAGMA busy_timeout=3000")
    return connection


@dataclass
class Dictionary:
    path: Path
    views: dict[str, list[str]]
    tables: dict[str, list[str]]
    properties: dict[str, dict[str, Any]]
    elements: list[str]
    process_params: list[str]
    text_params: list[str]
    brands: list[str]
    materials: list[str]
    states: list[str]
    meta_boundary: list[dict[str, Any]]
    facts: int
    documents: int
    samples: int
    size_bytes: int

    @property
    def performance_properties(self) -> list[str]:
        return [name for name, meta in self.properties.items() if meta["category"] == "性能"]

    @property
    def units(self) -> dict[str, set[str]]:
        units: dict[str, set[str]] = {}
        for name, meta in self.properties.items():
            units.setdefault(name, set()).add(meta["unit"] or "")
        return units


_DICTIONARY_CACHE: dict[tuple[str, int, int], Dictionary] = {}


def load_dictionary(path: Path | None = None) -> Dictionary:
    path = path or resolve_database()
    stat = path.stat()
    key = (str(path), stat.st_mtime_ns, stat.st_size)
    cached = _DICTIONARY_CACHE.get(key)
    if cached is not None:
        return cached

    connection = _connect(path)
    try:
        objects = connection.execute(
            "SELECT name, type FROM sqlite_master WHERE type IN ('table','view') "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name"
        ).fetchall()
        views: dict[str, list[str]] = {}
        tables: dict[str, list[str]] = {}
        for row in objects:
            columns = [r[1] for r in connection.execute(f'PRAGMA table_info("{row["name"]}")')]
            (views if row["type"] == "view" else tables)[row["name"]] = columns
        properties = {
            r["属性名"]: {"category": r["属性类别"], "unit": r["单位"], "range": r["合理区间"]}
            for r in connection.execute("SELECT 属性名, 属性类别, 单位, 合理区间 FROM properties")
        }
        elements = [r[0] for r in connection.execute(
            "SELECT DISTINCT 属性名 FROM facts WHERE 属性类别='成分' ORDER BY 属性名"
        )]
        process_params = [r[0] for r in connection.execute(
            "SELECT DISTINCT 属性名 FROM facts WHERE 属性类别='工艺' ORDER BY 属性名"
        )]
        text_params = [r[0] for r in connection.execute(
            "SELECT DISTINCT 属性名 FROM facts WHERE 属性类别='工艺' AND 数值 IS NULL ORDER BY 属性名"
        )]
        brands = [r[0] for r in connection.execute(
            "SELECT DISTINCT 牌号 FROM samples WHERE 牌号 IS NOT NULL AND TRIM(牌号)<>'' "
            "ORDER BY LENGTH(牌号) DESC, 牌号"
        )]
        materials = [r[0] for r in connection.execute(
            "SELECT DISTINCT 材料 FROM samples WHERE 材料 IS NOT NULL AND TRIM(材料)<>'' "
            "ORDER BY 材料"
        )]
        states = [r[0] for r in connection.execute(
            "SELECT DISTINCT TEXT_状态 FROM samples WHERE TEXT_状态 IS NOT NULL "
            "AND TRIM(TEXT_状态)<>'' ORDER BY LENGTH(TEXT_状态) DESC, TEXT_状态"
        )]
        meta_boundary = [dict(r) for r in connection.execute("SELECT * FROM meta_边界")]
        counts = connection.execute(
            "SELECT (SELECT COUNT(*) FROM facts), (SELECT COUNT(*) FROM documents), "
            "(SELECT COUNT(*) FROM samples)"
        ).fetchone()
    finally:
        connection.close()

    dictionary = Dictionary(
        path=path,
        views=views,
        tables=tables,
        properties=properties,
        elements=elements,
        process_params=process_params,
        text_params=text_params,
        brands=brands,
        materials=materials,
        states=states,
        meta_boundary=meta_boundary,
        facts=counts[0],
        documents=counts[1],
        samples=counts[2],
        size_bytes=stat.st_size,
    )
    _DICTIONARY_CACHE.clear()
    _DICTIONARY_CACHE[key] = dictionary
    return dictionary


def describe_database(path: Path | None = None) -> dict:
    """机器可读的数据字典：视图、列、属性词表、牌号、状态、边界卡。"""
    dic = load_dictionary(path)
    return {
        "database": _db_info(dic),
        "views": dic.views,
        "tables": dic.tables,
        "properties": dic.properties,
        "performance_properties": dic.performance_properties,
        "elements": dic.elements,
        "process_params": dic.process_params,
        "text_process_params": dic.text_params,
        "brands": dic.brands,
        "materials": dic.materials,
        "states": dic.states,
        "boundary": dic.meta_boundary,
        "rules": [
            "性能统计默认使用 v_性能_室温（已排除 low 置信度与高温数据）",
            "只有明确询问高温性能时才使用 v_性能_高温，并保留测试温度列",
            "牌号默认前缀匹配（材料 LIKE '牌号%'）；需要同族牌号时使用 brand_match=family",
            "结果必须同时给出数值、样本数和出处",
            "样本少于 3 条时需注明样本量过少",
            "查不到数据时回答“数据库中没有该数据”，不得编造",
            "硬度存在 HV/HBW/HRB 等多种单位，不可跨单位比较",
        ],
    }


def _db_info(dic: Dictionary | None = None) -> dict:
    dic = dic or load_dictionary()
    return {
        "file": dic.path.name,
        "size_bytes": dic.size_bytes,
        "facts": dic.facts,
        "documents": dic.documents,
        "samples": dic.samples,
        "sha256": _sha256(dic.path),
    }


_SHA_CACHE: dict[tuple[str, int], str] = {}


def _sha256(path: Path) -> str:
    stat = path.stat()
    key = (str(path), stat.st_mtime_ns)
    if key not in _SHA_CACHE:
        digest = hashlib.sha256()
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                digest.update(chunk)
        _SHA_CACHE[key] = digest.hexdigest()
    return _SHA_CACHE[key]


# --------------------------------------------------------------------------
# 查询规格校验
# --------------------------------------------------------------------------

def _require_member(value: Any, allowed: tuple[str, ...] | list[str], field_name: str):
    if value is None:
        return
    if value not in allowed:
        raise QueryError(
            "UnsupportedValue",
            f"{field_name}='{value}' 不受支持。",
            f"可选值：{', '.join(allowed)}",
        )


def _as_list(value: Any, field_name: str) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, list) and all(isinstance(v, str) and v.strip() for v in value):
        return [v.strip() for v in value]
    raise QueryError("InvalidSpec", f"{field_name} 必须是非空字符串或字符串数组。")


def _brand_exists(brand: str, match: str, dic: Dictionary) -> bool:
    if match == "exact":
        return brand in dic.materials
    if match == "family":
        return any(brand in value for value in dic.brands)
    return any(value.startswith(brand) for value in dic.materials)


def _brand_hint(brand: str, dic: Dictionary) -> str:
    candidates = difflib.get_close_matches(brand, dic.materials, n=5, cutoff=0.55)
    if candidates:
        return "相近牌号：" + ", ".join(candidates) + "；也可不写牌号做全库统计。"
    return ("请改用数据库中的牌号（如 6082 / 7075 / 6061 / AlSi10Mg / A356），"
            "或不写牌号做全库统计。")


def normalize_spec(spec: dict, dic: Dictionary) -> dict:
    if not isinstance(spec, dict):
        raise QueryError("InvalidSpec", "query 必须是对象。")
    unknown = set(spec) - {
        "kind", "property", "element", "parameter", "agg", "brand",
        "brands", "brand_match", "state", "states", "alloy_type", "temperature",
        "unit", "value_gt", "value_gte", "value_lt", "value_lte", "exclude_low",
        "group_by", "level", "order", "limit", "properties",
    }
    if unknown:
        raise QueryError("UnknownSpecField", f"不支持的规格字段：{', '.join(sorted(unknown))}")

    kind = spec.get("kind")
    _require_member(kind, ("property", "composition", "process", "cooccurrence"), "kind")
    if kind is None:
        raise QueryError("InvalidSpec", "query.kind 不能为空。",
                         "可选值：property, composition, process, cooccurrence")

    normalized: dict[str, Any] = {"kind": kind}
    normalized["brand_match"] = spec.get("brand_match") or "prefix"
    _require_member(normalized["brand_match"], BRAND_MATCH_VALUES, "brand_match")
    normalized["exclude_low"] = bool(spec.get("exclude_low", True))
    normalized["group_by"] = spec.get("group_by") or "none"
    _require_member(normalized["group_by"],
                    ("none", "state", "temperature", "unit", "brand", "alloy_type", "material"),
                    "group_by")
    normalized["level"] = spec.get("level") or "document"
    _require_member(normalized["level"], ("document", "sample"), "level")
    normalized["order"] = spec.get("order") or "desc"
    _require_member(normalized["order"], ("desc", "asc"), "order")

    brands = _as_list(spec.get("brands"), "brands")
    brand = spec.get("brand")
    if brand is not None and not isinstance(brand, str):
        raise QueryError("InvalidSpec", "brand 必须是字符串或 null。")
    if brand and brands:
        raise QueryError("InvalidSpec", "brand 与 brands 不能同时使用。")
    if brand:
        brands = [brand.strip()]
    for value in brands:
        if not _brand_exists(value, normalized["brand_match"], dic):
            raise QueryError(
                "UnknownBrand",
                f"知识库中没有牌号/材料 '{value}' 的记录。",
                _brand_hint(value, dic),
            )
    normalized["brands"] = brands

    states = _as_list(spec.get("states"), "states")
    state = spec.get("state")
    if state is not None and not isinstance(state, str):
        raise QueryError("InvalidSpec", "state 必须是字符串或 null。")
    if state and states:
        raise QueryError("InvalidSpec", "state 与 states 不能同时使用。")
    if state:
        states = [state.strip()]
    normalized["states"] = states

    if spec.get("alloy_type") is not None:
        if not isinstance(spec["alloy_type"], str) or not spec["alloy_type"].strip():
            raise QueryError("InvalidSpec", "alloy_type 必须是非空字符串或 null。")
        normalized["alloy_type"] = spec["alloy_type"].strip()
    else:
        normalized["alloy_type"] = None

    limit = spec.get("limit", 10)
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
        raise QueryError("InvalidSpec", "limit 必须是 1 到 100 的整数。")
    normalized["limit"] = limit

    for key in ("value_gt", "value_gte", "value_lt", "value_lte"):
        value = spec.get(key)
        if value is not None:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise QueryError("InvalidSpec", f"{key} 必须是数值。")
            normalized[key] = float(value)

    temperature = spec.get("temperature", "room")
    if temperature in (None, "room", "high"):
        normalized["temperature"] = temperature or "room"
    elif isinstance(temperature, bool) or not isinstance(temperature, (int, float)):
        raise QueryError("InvalidSpec", "temperature 只能是 'room'、'high' 或数值（℃）。")
    else:
        normalized["temperature"] = float(temperature)

    if "unit" in spec and spec.get("unit") is not None:
        if not isinstance(spec["unit"], str) or not spec["unit"].strip():
            raise QueryError("InvalidSpec", "unit 必须是非空字符串或 null。")
        normalized["unit"] = spec["unit"].strip()
    else:
        normalized["unit"] = None

    if kind == "property":
        _require_member(spec.get("property"), PROPERTY_NAMES, "property")
        if spec.get("property") is None:
            raise QueryError("InvalidSpec", "property 查询必须提供 property。",
                             f"可选值：{', '.join(PROPERTY_NAMES)}")
        normalized["property"] = spec["property"]
        _require_member(spec.get("agg") or "list",
                        ("max", "min", "avg", "count", "list", "distribution", "group_summary"),
                        "agg")
        normalized["agg"] = spec.get("agg") or "list"
        if (normalized["property"] == "硬度" and normalized["unit"] is None
                and normalized["agg"] in ("max", "min", "avg")):
            normalized["agg"] = "group_summary"
            normalized["group_by"] = "unit"
        if normalized["agg"] == "group_summary" and normalized["group_by"] == "none":
            raise QueryError("InvalidSpec", "group_summary 需要同时提供 group_by。")
    elif kind == "composition":
        element = spec.get("element")
        if element is None or (isinstance(element, str) and not element.strip()):
            normalized["element"] = None
        elif not isinstance(element, str):
            raise QueryError("InvalidSpec", "element 必须是字符串或 null。",
                             f"可选元素：{', '.join(dic.elements)}")
        elif element not in dic.elements:
            raise QueryError("UnknownElement", f"元素 '{element}' 不在成分表中。",
                             f"可选元素：{', '.join(dic.elements)}")
        else:
            normalized["element"] = element
        _require_member(spec.get("agg") or "list",
                        ("max", "min", "avg", "count", "list", "distribution", "group_summary"),
                        "agg")
        normalized["agg"] = spec.get("agg") or "list"
        if normalized["element"] is None and normalized["agg"] not in ("list", "count"):
            raise QueryError(
                "InvalidSpec",
                "不指定 element 时只能列出成分明细（agg=list/count），"
                "数值聚合必须指定 element。",
                f"可选元素：{', '.join(dic.elements)}",
            )
        if normalized["agg"] == "group_summary" and normalized["group_by"] == "none":
            raise QueryError("InvalidSpec", "group_summary 需要同时提供 group_by。")
    elif kind == "process":
        parameter = spec.get("parameter")
        if not isinstance(parameter, str) or not parameter.strip():
            raise QueryError("InvalidSpec", "process 查询必须提供 parameter。",
                             f"可选参数：{', '.join(dic.process_params)}")
        if parameter not in dic.process_params:
            raise QueryError("UnknownParameter", f"工艺参数 '{parameter}' 不存在。",
                             f"可选参数：{', '.join(dic.process_params)}")
        normalized["parameter"] = parameter
        _require_member(spec.get("agg") or "list",
                        ("max", "min", "avg", "count", "list", "distribution", "group_summary"),
                        "agg")
        normalized["agg"] = spec.get("agg") or "list"
        if parameter in dic.text_params and normalized["agg"] in ("max", "min", "avg"):
            raise QueryError(
                "TextParameter",
                f"工艺参数 '{parameter}' 是文本型（数值列为空），不能做数值聚合。",
                "请使用 agg=distribution 或 agg=list。",
            )
        if normalized["agg"] == "group_summary" and normalized["group_by"] == "none":
            raise QueryError("InvalidSpec", "group_summary 需要同时提供 group_by。")
    else:
        properties = _as_list(spec.get("properties"), "properties")
        if len(properties) < 2:
            raise QueryError("InvalidSpec", "cooccurrence 需要 2 到 3 个性能属性。")
        for name in properties:
            if name not in PROPERTY_NAMES:
                raise QueryError("UnknownProperty", f"性能属性 '{name}' 不存在。",
                                 f"可选值：{', '.join(PROPERTY_NAMES)}")
        normalized["properties"] = properties

    if normalized["group_by"] == "temperature" and kind not in ("property", "cooccurrence"):
        raise QueryError("InvalidSpec", "只有性能/共现查询支持按测试温度分组。")

    return normalized


# --------------------------------------------------------------------------
# SQL 编译
# --------------------------------------------------------------------------

@dataclass
class Scope:
    table: str
    where: list[str] = field(default_factory=list)
    params: list[Any] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)

    def clause(self) -> str:
        return " AND ".join(self.where) if self.where else "1=1"


def _add_brand(scope: Scope, brands: list[str], match: str) -> None:
    for brand in brands:
        if match == "prefix":
            scope.where.append("材料 LIKE ?")
            scope.params.append(f"{brand}%")
        elif match == "family":
            scope.where.append("材料 IN (SELECT 材料 FROM samples WHERE 牌号 LIKE ?)")
            scope.params.append(f"%{brand}%")
        else:
            scope.where.append("材料 = ?")
            scope.params.append(brand)


def _add_states(scope: Scope, states: list[str], has_state_column: bool) -> None:
    if not states:
        return
    placeholders = ",".join("?" * len(states))
    if has_state_column:
        scope.where.append(f"状态 IN ({placeholders})")
        scope.params.extend(states)
    else:
        scope.where.append(
            f"材料 IN (SELECT 材料 FROM samples WHERE TEXT_状态 IN ({placeholders}))"
        )
        scope.params.extend(states)


def _property_scope(spec: dict) -> Scope:
    temperature = spec.get("temperature", "room")
    exclude_low = spec.get("exclude_low", True)
    numeric_temperature = isinstance(temperature, (int, float)) and not isinstance(temperature, bool)

    if exclude_low:
        if numeric_temperature:
            scope = Scope("v_性能_高温", ["测试温度 = ?"], [float(temperature)])
        elif temperature == "high":
            scope = Scope("v_性能_高温")
        else:
            scope = Scope("v_性能_室温")
    else:
        scope = Scope("v_性能")
        if numeric_temperature:
            scope.where.append("测试温度 = ?")
            scope.params.append(float(temperature))
        elif temperature == "high":
            scope.where.append("测试温度 IS NOT NULL")
        else:
            scope.where.append("测试温度 IS NULL")

    scope.where.append("属性名 = ?")
    scope.params.append(spec["property"])
    if spec.get("unit"):
        scope.where.append("单位 = ?")
        scope.params.append(spec["unit"])
    _add_brand(scope, spec.get("brands") or [], spec.get("brand_match", "prefix"))
    _add_states(scope, spec.get("states") or [], True)
    if spec.get("alloy_type"):
        scope.where.append("铝合金类型 = ?")
        scope.params.append(spec["alloy_type"])
    return scope


def _composition_scope(spec: dict) -> Scope:
    scope = Scope("v_成分", [], [])
    if spec.get("element"):
        scope.where.append("元素 = ?")
        scope.params.append(spec["element"])
    if spec.get("exclude_low", True):
        scope.where.append("置信度 <> 'low'")
    _add_brand(scope, spec.get("brands") or [], spec.get("brand_match", "prefix"))
    _add_states(scope, spec.get("states") or [], False)
    if spec.get("alloy_type"):
        scope.where.append("铝合金类型 = ?")
        scope.params.append(spec["alloy_type"])
    return scope


def _process_scope(spec: dict) -> Scope:
    scope = Scope("v_工艺", ["参数 = ?"], [spec["parameter"]])
    if spec.get("exclude_low", True):
        scope.where.append("置信度 <> 'low'")
    _add_brand(scope, spec.get("brands") or [], spec.get("brand_match", "prefix"))
    _add_states(scope, spec.get("states") or [], True)
    for key, operator in (("value_gt", ">"), ("value_gte", ">="),
                          ("value_lt", "<"), ("value_lte", "<=")):
        if key in spec:
            scope.where.append(f"数值 {operator} ?")
            scope.params.append(spec[key])
    return scope


FACT_COLUMNS = {
    "property": "材料, 状态, 样品ID, 文献编号, 数值, 单位, 出处, 置信度",
    "composition": "元素, 材料, 样品ID, 文献编号, 数值, 单位, 出处, 置信度",
    "process": "参数, 材料, 状态, 样品ID, 文献编号, 数值, 数值文本, 单位, 出处, 置信度",
}


def _group_column(spec: dict, table_has_temperature: bool) -> str:
    group_by = spec["group_by"]
    if group_by == "none":
        raise QueryError("InvalidSpec", "group_by=none 不能用于 group_summary。")
    if group_by == "temperature" and not table_has_temperature:
        raise QueryError("InvalidSpec", "该数据源没有测试温度列。")
    return GROUP_COLUMNS[group_by]


def _main_sql(kind: str, spec: dict, scope: Scope, text_mode: bool = False) -> tuple[str, list[Any]]:
    agg = spec.get("agg")
    table, clause = scope.table, scope.clause()
    params = list(scope.params)
    limit = spec.get("limit", 10)
    columns = FACT_COLUMNS[kind]

    if agg in ("max", "min"):
        direction = "DESC" if agg == "max" else "ASC"
        if kind == "process" and text_mode:
            sql = (f"SELECT {columns} FROM {table} WHERE {clause} "
                   f"ORDER BY 文献编号 LIMIT ?")
            return sql, params + [limit]
        sql = (f"SELECT {columns} FROM {table} WHERE {clause} "
               f"ORDER BY 数值 {direction} LIMIT ?")
        return sql, params + [limit]

    if agg == "list":
        if kind == "process" and text_mode:
            order = "文献编号"
        else:
            order = "数值 ASC" if spec.get("order") == "asc" else "数值 DESC"
        sql = f"SELECT {columns} FROM {table} WHERE {clause} ORDER BY {order} LIMIT ?"
        return sql, params + [limit]

    if agg == "count":
        labels = ("记录数", "文献数", "材料数", "样品数")
        element_count = ", COUNT(DISTINCT 元素) AS 元素数" if kind == "composition" else ""
        sql = (
            f"SELECT COUNT(*) AS {labels[0]}, COUNT(DISTINCT 文献编号) AS {labels[1]}, "
            f"COUNT(DISTINCT 材料) AS {labels[2]}, "
            f"COUNT(DISTINCT 文献编号 || '|' || 样品ID) AS {labels[3]}{element_count} "
            f"FROM {table} WHERE {clause}"
        )
        return sql, params

    if agg == "avg":
        sql = (
            f"SELECT COUNT(*) AS 样本数, ROUND(AVG(数值),1) AS 平均值, "
            f"MIN(数值) AS 最小值, MAX(数值) AS 最大值, "
            f"COUNT(DISTINCT 文献编号) AS 文献数, COUNT(DISTINCT 材料) AS 材料数 "
            f"FROM {table} WHERE {clause}"
        )
        return sql, params

    if agg == "distribution":
        value_column = "数值文本" if (kind == "process" and text_mode) else "数值"
        sql = (
            f"SELECT {value_column} AS 取值, COUNT(*) AS 条数 FROM {table} "
            f"WHERE {clause} GROUP BY {value_column} "
            f"ORDER BY 条数 DESC, 取值 DESC LIMIT ?"
        )
        return sql, params + [limit]

    if agg == "group_summary":
        group_column = _group_column(spec, kind in ("property", "cooccurrence"))
        sql = (
            f"SELECT {group_column} AS 分组, COUNT(*) AS 样本数, "
            f"ROUND(AVG(数值),1) AS 平均值, MIN(数值) AS 最小值, MAX(数值) AS 最大值 "
            f"FROM {table} WHERE {clause} GROUP BY {group_column} "
            f"ORDER BY 样本数 DESC"
        )
        return sql, params

    raise QueryError("InvalidSpec", f"未知聚合方式：{agg}")


def _stats_sql(kind: str, scope: Scope) -> tuple[str, list[Any]]:
    sql = (
        f"SELECT COUNT(*) AS count, ROUND(AVG(数值),1) AS avg, MIN(数值) AS min, "
        f"MAX(数值) AS max, COUNT(DISTINCT 文献编号) AS documents, "
        f"COUNT(DISTINCT 材料) AS materials, COUNT(DISTINCT 单位) AS units "
        f"FROM {scope.table} WHERE {scope.clause()}"
    )
    return sql, list(scope.params)


def _cooccurrence_sql(spec: dict) -> tuple[Scope, str, list[Any]]:
    temperature = spec.get("temperature", "room")
    if spec.get("exclude_low", True):
        scope = Scope("v_性能_高温" if temperature != "room" else "v_性能_室温")
    else:
        scope = Scope("v_性能")
        scope.where.append("测试温度 IS NOT NULL" if temperature != "room"
                           else "测试温度 IS NULL")
    _add_brand(scope, spec.get("brands") or [], spec.get("brand_match", "prefix"))
    _add_states(scope, spec.get("states") or [], True)
    if spec.get("alloy_type"):
        scope.where.append("铝合金类型 = ?")
        scope.params.append(spec["alloy_type"])
    placeholders = ",".join("?" * len(spec["properties"]))
    scope.where.append(f"属性名 IN ({placeholders})")
    scope.params.extend(spec["properties"])
    key = "文献编号" if spec["level"] == "document" else "文献编号 || '|' || 样品ID"
    label = "文献数" if spec["level"] == "document" else "样品数"
    sql = (
        f"SELECT COUNT(*) AS {label} FROM (SELECT {key} AS key FROM {scope.table} "
        f"WHERE {scope.clause()} GROUP BY key "
        f"HAVING COUNT(DISTINCT 属性名) = {len(spec['properties'])})"
    )
    return scope, sql, list(scope.params)


# --------------------------------------------------------------------------
# 执行与后处理
# --------------------------------------------------------------------------

def _authorizer(action: int, arg1: str | None, arg2: str | None,
                dbname: str | None, trigger: str | None) -> int:
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_RECURSIVE:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ:
        return sqlite3.SQLITE_OK if (arg1 or "") in ALLOWED_TABLES else sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_FUNCTION:
        return sqlite3.SQLITE_OK if (arg2 or "").lower() in ALLOWED_FUNCTIONS else sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_DENY


def _strip_literals(sql: str) -> str:
    return re.sub(r"'(?:[^']|'')*'", "''", sql)


def prepare_sql(sql: str) -> str:
    if not isinstance(sql, str) or not sql.strip():
        raise QueryError("InvalidSql", "sql 不能为空。")
    body = sql.strip()
    if body.endswith(";"):
        body = body[:-1].strip()
    if ";" in _strip_literals(body):
        raise QueryError("MultipleStatements", "只允许一条 SQLite 语句。",
                         "请删除多余的分号，只保留一个 SELECT。")
    probe = re.sub(r"^\s*(?:--[^\n]*\n|/\*.*?\*/\s*)*", "", body, flags=re.DOTALL).strip()
    if not re.match(r"(?is)^(select|with)\b", probe):
        raise QueryError("NotReadOnly", "只允许 SELECT 或 WITH 查询。", "请使用只读查询。")
    scrubbed = _strip_literals(probe).lower()
    if WRITE_KEYWORDS.search(scrubbed):
        raise QueryError("NotReadOnly", "SQL 包含写操作或非只读关键字。", "只允许 SELECT。")
    if any(name in scrubbed for name in FORBIDDEN_OBJECTS):
        raise QueryError("ForbiddenObject", "禁止访问 sqlite_master 等系统对象。")
    return body


def _sql_error_hint(sql: str, dic: Dictionary, exc: sqlite3.Error) -> str:
    message = str(exc)
    lowered = sql.lower()
    hints: list[str] = []
    if "no such column" in message:
        column = message.split(":", 1)[-1].strip()
        for name, columns in dic.views.items():
            if name.lower() in lowered:
                hints.append(f"{name} 的列：{', '.join(columns)}")
        if not hints:
            hints.append("可用视图：" + ", ".join(dic.views))
        hints.append(f"未找到列 {column}；请使用上表列名（区分中文列名，如 数值/出处/文献编号）。")
    elif "no such table" in message:
        hints.append("可用视图：" + ", ".join(dic.views))
        hints.append("可用表：" + ", ".join(dic.tables))
    elif "not authorized" in message:
        hints.append("只允许读取 views/tables 白名单，且只允许聚合、字符串等只读函数。")
    elif "interrupted" in message:
        hints.append("查询超时，请增加过滤条件（牌号/属性名/参数）后重试。")
    return "；".join(hints)


def execute_sql(sql: str, max_rows: int, dic: Dictionary) -> dict:
    body = prepare_sql(sql)
    connection = _connect(dic.path)
    deadline = time.monotonic() + STATEMENT_SECONDS
    try:
        connection.set_authorizer(_authorizer)
        connection.set_progress_handler(
            lambda: 1 if time.monotonic() > deadline else 0, 10_000
        )
        try:
            cursor = connection.execute(body)
        except sqlite3.DatabaseError as exc:
            raise QueryError("SqlRejected", f"SQL 无法执行：{exc}",
                             _sql_error_hint(body, dic, exc)) from exc
        columns = [item[0] for item in cursor.description or []]
        fetched = cursor.fetchmany(max_rows + 1)
        truncated = len(fetched) > max_rows
        rows = [dict(zip(columns, tuple(row))) for row in fetched[:max_rows]]
        return {
            "columns": columns,
            "rows": rows,
            "row_count": len(rows),
            "truncated": truncated,
        }
    except sqlite3.DatabaseError as exc:
        raise QueryError("SqlRejected", f"SQL 无法执行：{exc}",
                         _sql_error_hint(body, dic, exc)) from exc
    finally:
        connection.set_progress_handler(None, 0)
        connection.close()


def _fetch(dic: Dictionary, sql: str, params: list[Any]) -> list[dict]:
    connection = _connect(dic.path)
    try:
        cursor = connection.execute(sql, params)
        columns = [item[0] for item in cursor.description or []]
        return [dict(zip(columns, tuple(row))) for row in cursor.fetchall()]
    finally:
        connection.close()


def _evidence(sql: str, params: list[Any], dic: Dictionary,
              kind: str = "measurement", limit: int = 20) -> list[dict]:
    rows = _fetch(dic, sql, params)
    evidence = []
    for row in rows[:limit]:
        document = row.get("文献编号")
        location = row.get("出处")
        if not document and not location:
            continue
        value = row.get("数值")
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            numeric_value: Any = value
        elif value is None:
            numeric_value = row.get("数值文本")
        else:
            numeric_value = str(value)
        source = " · ".join(part for part in (document, location) if part)
        evidence.append({
            "kind": kind,
            "source": source,
            "value": numeric_value,
            "unit": row.get("单位"),
            "document_id": document,
            "location": location,
            "sample_id": row.get("样品ID"),
        })
    return evidence


def _evidence_for_scope(kind: str, scope: Scope, dic: Dictionary,
                        text_mode: bool = False, limit: int = 20) -> list[dict]:
    if kind == "process":
        select = "文献编号, 出处, 数值, 数值文本, 单位, 样品ID"
    elif kind == "composition":
        select = "文献编号, 出处, 数值, 单位, 样品ID, 材料"
    else:
        select = "文献编号, 出处, 数值, 单位, 样品ID, 材料"
    order = "文献编号" if text_mode else "数值 DESC"
    sql = (f"SELECT {select} FROM {scope.table} WHERE {scope.clause()} "
           f"ORDER BY {order} LIMIT {int(limit)}")
    return _evidence(sql, list(scope.params), dic)


def _boundary(spec: dict, dic: Dictionary) -> tuple[list[dict], list[str]]:
    brands = spec.get("brands") or []
    if spec.get("kind") != "property" or len(brands) != 1:
        return [], []
    brand = brands[0]
    boundary: list[dict] = []
    mismatches: list[str] = []
    meta = {(row["牌号"], row["属性名"]): row for row in dic.meta_boundary}
    for metric in METRICS:
        probe = dict(spec)
        probe["property"] = metric
        scope = _property_scope(probe)
        count = _fetch(dic, f"SELECT COUNT(*) AS n FROM {scope.table} WHERE {scope.clause()}",
                       list(scope.params))[0]["n"]
        hint = "充足" if count >= 10 else ("偏少" if count >= 3 else "极少，回答须注明样本不足")
        boundary.append({"牌号": brand, "属性名": metric, "条数": count, "提示": hint,
                         "口径": "室温" if spec.get("temperature") == "room" else "高温"})
        known = meta.get((brand, metric))
        if spec.get("temperature") == "room" and known is not None and known["条数"] != count:
            mismatches.append(f"{metric} {known['条数']}→{count}")
    warnings = []
    if mismatches:
        warnings.append(
            f"meta_边界 为旧口径（可能含高温/低置信度），与实时室温统计不一致"
            f"（{brand}: {'、'.join(mismatches)}），请以实时统计为准。"
        )
    return boundary, warnings


def _unit_note(kind: str, spec: dict, statistics: dict | None, rows: list[dict]) -> list[str]:
    warnings = []
    units = {row.get("单位") for row in rows if row.get("单位")}
    if spec.get("kind") == "property" and spec.get("property") == "硬度" and not spec.get("unit"):
        if statistics and statistics.get("units", 0) > 1:
            warnings.append("硬度单位不统一（如 HV/HBW/HRB），已按单位分别统计，不可跨单位比较。")
        elif len(units) > 1:
            warnings.append("结果包含多种硬度单位，不可直接比较，请按单位筛选（unit）。")
    return warnings


def _chinese_source_note(rows: list[dict], evidence: list[dict]) -> list[str]:
    documents = {str(row.get("文献编号")) for row in rows if row.get("文献编号")}
    documents |= {str(item.get("document_id")) for item in evidence if item.get("document_id")}
    if any(doc.upper().startswith("CN") for doc in documents):
        return ["部分证据来自中文文献，出处为汇总表行号，溯源弱于英文原文页码。"]
    return []


def _scope_for(spec: dict) -> Scope:
    kind = spec.get("kind")
    if kind == "property":
        return _property_scope(spec)
    if kind == "composition":
        return _composition_scope(spec)
    if kind == "process":
        return _process_scope(spec)
    scope, _, _ = _cooccurrence_sql(spec)
    return scope


def _brand_coverage_note(spec: dict, dic: Dictionary) -> list[str]:
    brands = spec.get("brands") or []
    if not brands or spec.get("brand_match") != "prefix":
        return []
    notes = []
    for brand in brands:
        try:
            family_spec = dict(spec)
            family_spec["brands"] = [brand]
            family_spec["brand_match"] = "family"
            scope = _scope_for(family_spec)
            prefix_spec = dict(spec)
            prefix_spec["brands"] = [brand]
            prefix_scope = _scope_for(prefix_spec)
            prefix_count = _fetch(
                dic, f"SELECT COUNT(*) AS n FROM {prefix_scope.table} "
                     f"WHERE {prefix_scope.clause()}",
                list(prefix_scope.params))[0]["n"]
            family_count = _fetch(
                dic, f"SELECT COUNT(*) AS n FROM {scope.table} WHERE {scope.clause()}",
                list(scope.params))[0]["n"]
        except (QueryError, sqlite3.Error):
            continue
        if family_count > prefix_count:
            notes.append(
                f"牌号按前缀匹配（材料 LIKE '{brand}%'）命中 {prefix_count} 条；"
                f"同族牌号（如 AA{brand}）另有 {family_count - prefix_count} 条未纳入，"
                f"需要全族数据请设置 brand_match=family。"
            )
    return notes


def _base_warnings(sample_size: int | None, row_count: int) -> list[str]:
    warnings = []
    if row_count == 0 or sample_size == 0:
        return ["数据库中没有该数据（未查询到符合条件的记录），不得编造。"]
    if sample_size is not None:
        if sample_size < 3:
            warnings.append(f"样本量过少，结论仅供参考（n={sample_size}，少于 3 条）。")
        elif sample_size < 10:
            warnings.append(f"样本量偏少（n={sample_size}），结论需谨慎。")
    return warnings


def execute_spec(spec: dict, max_rows: int, dic: Dictionary) -> dict:
    kind = spec["kind"]
    warnings: list[str] = []
    evidence: list[dict] = []
    boundary: list[dict] = []
    statistics: dict | None = None

    if kind == "cooccurrence":
        scope, sql, params = _cooccurrence_sql(spec)
        rows = _fetch(dic, sql, params)
        sample_size = rows[0].get("文献数", rows[0].get("样品数", 0)) if rows else 0
        statistics = {"count": sample_size, "level": spec["level"],
                      "properties": spec["properties"]}
        key = "文献编号" if spec["level"] == "document" else "文献编号 || '|' || 样品ID"
        label = "文献编号" if spec["level"] == "document" else "样品ID"
        doc_sql = (f"SELECT DISTINCT {key} AS 文献编号 FROM {scope.table} "
                   f"WHERE {scope.clause()} GROUP BY {key} "
                   f"HAVING COUNT(DISTINCT 属性名) = {len(spec['properties'])} LIMIT 20")
        for row in _fetch(dic, doc_sql, list(scope.params)):
            document = row.get("文献编号")
            evidence.append({"kind": "literature", "source": str(document),
                             "value": None, "unit": None, "document_id": document,
                             "location": None, "sample_id": None})
        warnings.extend(_base_warnings(sample_size, len(rows)))
        warnings.extend(_brand_coverage_note(spec, dic))
        warnings.extend(_chinese_source_note(rows, evidence))
        return {"columns": list(rows[0].keys()) if rows else [], "rows": rows,
                "row_count": len(rows),
                "sample_size": sample_size, "statistics": statistics,
                "evidence": evidence, "warnings": warnings, "boundary": boundary,
                "scope": {"table": scope.table, "where": scope.where,
                          "params": scope.params, "level": spec["level"]}}

    if kind == "property":
        scope = _property_scope(spec)
        text_mode = False
    elif kind == "composition":
        scope = _composition_scope(spec)
        text_mode = False
    else:
        scope = _process_scope(spec)
        text_mode = spec["parameter"] in dic.text_params

    sql, params = _main_sql(kind, spec, scope, text_mode)
    rows = _fetch(dic, sql, params)

    count_row = _fetch(dic, f"SELECT COUNT(*) AS n FROM {scope.table} WHERE {scope.clause()}",
                       list(scope.params))[0]
    sample_size = int(count_row["n"])

    if spec["agg"] == "count":
        statistics = {key: (int(value) if isinstance(value, int) else value)
                      for key, value in rows[0].items()} if rows else {"count": 0}
        statistics["scope_count"] = sample_size
    else:
        try:
            stats_rows = _fetch(dic, *_stats_sql(kind, scope))
        except sqlite3.DatabaseError:
            stats_rows = []
        if stats_rows:
            raw = stats_rows[0]
            statistics = {key: raw.get(key) for key in
                          ("count", "avg", "min", "max", "documents", "materials", "units")}
            statistics["count"] = int(statistics["count"] or 0)

    if spec["agg"] == "group_summary":
        evidence = []
        group_column = GROUP_COLUMNS[spec["group_by"]]
        for group_value in [row.get("分组") for row in rows]:
            group_scope = Scope(scope.table, list(scope.where) + [f"{group_column} = ?"],
                                list(scope.params) + [group_value])
            evidence.extend(_evidence_for_scope(kind, group_scope, dic, text_mode, limit=4))
    else:
        evidence = _evidence_for_scope(kind, scope, dic, text_mode)

    if sample_size > 20 and kind != "cooccurrence":
        low = _fetch(
            dic,
            f"SELECT 文献编号, 出处, 数值, {'数值文本' if text_mode else '单位'}, "
            f"样品ID{', 材料' if kind != 'process' else ''} FROM {scope.table} "
            f"WHERE {scope.clause()} ORDER BY 数值 ASC LIMIT 10",
            list(scope.params),
        )
        have = {(item.get("document_id"), item.get("location"), item.get("value")) for item in evidence}
        for row in low:
            key = (row.get("文献编号"), row.get("出处"), row.get("数值"))
            if key in have:
                continue
            evidence.append({
                "kind": "measurement",
                "source": " · ".join(p for p in (row.get("文献编号"), row.get("出处")) if p),
                "value": row.get("数值"),
                "unit": row.get("单位"),
                "document_id": row.get("文献编号"),
                "location": row.get("出处"),
                "sample_id": row.get("样品ID"),
            })
    evidence = evidence[:20]

    warnings.extend(_base_warnings(sample_size, len(rows)))
    if spec.get("temperature") == "high" or (
        isinstance(spec.get("temperature"), (int, float)) and spec.get("temperature") != "room"
    ):
        warnings.append("统计口径为高温测试数据（测试温度 300/400 ℃），不能与室温强度混算。")
    warnings.extend(_unit_note(kind, spec, statistics, rows))
    warnings.extend(_brand_coverage_note(spec, dic))
    warnings.extend(_chinese_source_note(rows, evidence))

    if kind == "property":
        boundary, boundary_warnings = _boundary(spec, dic)
        warnings.extend(boundary_warnings)

    if rows and kind in ("property", "composition", "process"):
        columns = set(rows[0])
        if "数值" in columns and not ({"出处", "文献编号"} & columns):
            warnings.append("结果缺少出处或文献编号，不满足可追溯要求。")

    return {
        "columns": list(rows[0].keys()) if rows else [],
        "rows": rows,
        "row_count": len(rows),
        "sample_size": sample_size,
        "statistics": statistics,
        "evidence": evidence,
        "warnings": warnings,
        "boundary": boundary,
        "scope": {"table": scope.table, "where": scope.where,
                  "params": scope.params, "brand_match": spec.get("brand_match"),
                  "temperature": spec.get("temperature")},
    }


def _warnings_for_sql(sql: str, columns: list[str], rows: list[dict],
                      dic: Dictionary) -> list[str]:
    warnings: list[str] = []
    lowered = sql.lower()
    if re.search(r"\bv_性能\b", lowered) and "v_性能_" not in lowered:
        warnings.append("查询使用 v_性能 全量表，包含 low 置信度（41 条）与高温数据（51 条）；"
                        "性能统计应改用 v_性能_室温 或 v_性能_高温。")
    if "v_性能_高温" in lowered and "测试温度" not in columns:
        warnings.append("高温数据必须保留并说明测试温度列（300/400 ℃）。")
    if rows and not ({"出处", "文献编号"} & set(columns)):
        warnings.append("结果缺少出处和文献编号，不满足可追溯要求。")
    if rows and ({"数值", "平均值", "最大值", "最小值", "条数"} & set(columns)):
        units = {row.get("单位") for row in rows if row.get("单位")}
        if len(units) > 1:
            warnings.append("结果包含多种单位（如 HV/HBW），不可跨单位比较。")
    if len(rows) < 3 and rows:
        warnings.append(f"返回行数不足 3（n={len(rows)}）；若作为统计结论请注明样本量过少。")
    warnings.extend(_chinese_source_note(rows, []))
    return warnings


def _statistics_from_sql(columns: list[str], rows: list[dict]) -> dict | None:
    if len(rows) != 1:
        return None
    row = rows[0]
    if not ({"样本数", "平均值", "最小值", "最大值", "count", "avg"} & set(columns)):
        return None
    statistics = {}
    for key in ("样本数", "平均值", "最小值", "最大值", "count", "avg", "min", "max",
                "文献数", "材料数", "记录数", "样品数"):
        if key in row:
            statistics[key] = row[key]
    return statistics or None


# --------------------------------------------------------------------------
# 自然语言问题路由
# --------------------------------------------------------------------------

def _normalized_text(text: str) -> str:
    return text.replace("℃", "℃").replace("°C", "℃").replace("° C", "℃")


def _find_element(question: str, dic: Dictionary) -> str | None:
    for element in sorted(dic.elements, key=len, reverse=True):
        pattern = r"(?<![A-Za-z])" + re.escape(element) + r"(?![A-Za-z])"
        if re.search(pattern, question):
            return element
    for element, aliases in ELEMENT_ALIASES.items():
        if element not in dic.elements:
            continue
        if any(alias in question for alias in aliases):
            return element
    return None


def _find_property(question: str) -> str | None:
    for name, aliases in PROPERTY_ALIASES.items():
        if any(alias in question for alias in aliases):
            return name
    return None


def _find_properties(question: str) -> list[str]:
    found: list[tuple[int, str]] = []
    for name, aliases in PROPERTY_ALIASES.items():
        positions = [question.find(alias) for alias in aliases if alias in question]
        if positions:
            found.append((min(positions), name))
    seen: set[str] = set()
    ordered = []
    for _, name in sorted(found):
        if name not in seen:
            seen.add(name)
            ordered.append(name)
    return ordered


def _find_parameter(question: str, dic: Dictionary) -> str | None:
    for name in sorted(dic.process_params, key=len, reverse=True):
        if name in question:
            return name
    for name, aliases in PROCESS_ALIASES.items():
        if name not in dic.process_params:
            continue
        if any(alias in question for alias in aliases):
            return name
    return None


def _find_brand(question: str, dic: Dictionary) -> tuple[str | None, list[str]]:
    lowered = question.lower()
    states: list[str] = []
    for brand in dic.brands:
        token = brand.strip()
        if len(token) < 3:
            continue
        pattern = r"(?<![A-Za-z0-9])" + re.escape(token.lower()) + r"(?![A-Za-z0-9])"
        if re.search(pattern, lowered):
            base = token
            if "-" in token:
                prefix, suffix = token.rsplit("-", 1)
                if suffix in dic.states:
                    base = prefix
                    states.append(suffix)
            return base, states
    match = re.search(r"(?<![A-Za-z0-9])((?:[A-Za-z]{2}\s*)?\d{4}[A-Za-z]?)(?![A-Za-z0-9])",
                      question)
    if match:
        token = match.group(1).replace(" ", "").upper()
        if re.fullmatch(r"\d{4}", token) and re.search(rf"{token}\s*年", question):
            return None, states
        return token, states
    match = re.search(r"(?<![A-Za-z0-9])([A-Za-z]{2,}\d{2,}[A-Za-z0-9]*)(?![A-Za-z0-9])",
                      question)
    if match:
        return match.group(1), states
    match = re.search(r"(?<![A-Za-z0-9])([A-Za-z]\d{3}(?:\.\d)?)(?![A-Za-z0-9])", question)
    if match:
        return match.group(1), states
    return None, states


def _find_states(question: str, dic: Dictionary) -> list[str]:
    found: list[tuple[int, str]] = []
    for state in dic.states:
        if len(state) < 2:
            continue
        position = question.find(state)
        if position >= 0:
            found.append((position, state))
    if "O态" in question:
        found.append((question.find("O态"), "O"))
    ordered = []
    for _, state in sorted(found):
        if state not in ordered:
            ordered.append(state)
    return ordered


def _extract_temperatures(question: str) -> list[float]:
    values: list[float] = []
    text = _normalized_text(question)
    for match in re.finditer(
        r"((?:\d{2,4}(?:\.\d+)?\s*[/、,~\-和]\s*)+\d{2,4}(?:\.\d+)?)\s*(?:℃|度)", text
    ):
        values.extend(float(v) for v in re.findall(r"\d{2,4}(?:\.\d+)?", match.group(1)))
    for match in re.finditer(r"(\d{2,4}(?:\.\d+)?)\s*(?:℃|度)", text):
        values.append(float(match.group(1)))
    for match in re.finditer(r"(\d{2,4}(?:\.\d+)?)\s*K\b", text):
        values.append(float(match.group(1)) - 273.15)
    unique = []
    for value in values:
        if 20 <= value <= 1000 and value not in unique:
            unique.append(value)
    return unique


def _extract_count(question: str) -> int | None:
    match = re.search(r"(?:前|top|Top|TOP)?\s*([一二两三四五六七八九十\d]+)\s*个", question)
    if match:
        raw = match.group(1)
        if raw.isdigit():
            return int(raw)
        if raw in CN_NUMBERS:
            return CN_NUMBERS[raw]
    match = re.search(r"(?:前|top)\s*(\d+)", question)
    if match:
        return int(match.group(1))
    return None


def _extract_threshold(question: str) -> tuple[str | None, float | None]:
    patterns = (
        (r"(高于|大于|超过|超出|>|高过)\s*([0-9]+(?:\.[0-9]+)?)", "value_gt"),
        (r"(不低于|不小于|>=|至少)\s*([0-9]+(?:\.[0-9]+)?)", "value_gte"),
        (r"(低于|小于|不足|<)\s*([0-9]+(?:\.[0-9]+)?)", "value_lt"),
        (r"(不高于|不大于|<=|至多)\s*([0-9]+(?:\.[0-9]+)?)", "value_lte"),
    )
    for pattern, key in patterns:
        match = re.search(pattern, question)
        if match:
            return key, float(match.group(2))
    return None, None


FAMILY_HINTS = ("全族", "同族", "整个系列", "全系列", "该系列", "系列内", "所有牌号")


def route_question(question: str, dic: Dictionary) -> tuple[dict, list[str]]:
    """把中文问题解析为查询规格；返回 (spec, 解析说明/告警)。"""
    spec, notes = _route_question_core(question, dic)
    if spec.get("brands") and any(hint in question for hint in FAMILY_HINTS):
        spec["brand_match"] = "family"
        notes.append("按同族牌号匹配（brand_match=family），包含 AA/EN AW/改性写法")
    return spec, notes


def _route_question_core(question: str, dic: Dictionary) -> tuple[dict, list[str]]:
    """把中文问题解析为查询规格；返回 (spec, 解析说明/告警)。"""
    text = question.strip()
    notes: list[str] = []
    brands = []
    brand, brand_states = _find_brand(text, dic)
    if brand:
        brands = [brand]
        notes.append(f"识别牌号：{brand}")
    states = _find_states(text, dic)
    for state in brand_states:
        if state not in states:
            states.append(state)
    if states:
        notes.append(f"识别状态：{', '.join(states)}")

    properties = _find_properties(text)
    element = _find_element(text, dic)
    parameter = _find_parameter(text, dic)

    if ("同时" in text or "既有" in text or "均有" in text) and len(properties) >= 2:
        spec: dict[str, Any] = {
            "kind": "cooccurrence",
            "properties": properties[:3],
            "level": "sample" if ("样品" in text and "文献" not in text) else "document",
            "brands": brands,
            "states": states,
        }
        notes.append("识别为多性能共现统计")
        return spec, notes

    wants_composition = element and (
        "成分" in text or "含量" in text or "wt" in text.lower() or "元素" in text
        or (not properties and not parameter)
    )
    if wants_composition:
        spec = {"kind": "composition", "element": element, "brands": brands,
                "states": states}
        agg = _detect_agg(text, default="list")
        spec["agg"] = agg
        if agg in ("max", "min", "list"):
            spec["limit"] = 1 if agg in ("max", "min") else _extract_count(text) or 10
        elif agg == "distribution":
            spec["limit"] = _extract_count(text) or 10
        notes.append(f"识别为成分查询：元素 {element}")
        return spec, notes

    if "成分" in text and not properties:
        spec = {"kind": "composition", "brands": brands, "states": states,
                "agg": "count" if re.search(r"(几|多少)(种)?元素", text) else "list"}
        if spec["agg"] == "list":
            spec["limit"] = _extract_count(text) or 20
        notes.append("识别为成分明细查询（未指定元素）")
        return spec, notes

    if parameter and not (properties and "强度" in text and "温度" not in text):
        spec = {"kind": "process", "parameter": parameter, "brands": brands,
                "states": states}
        key, value = _extract_threshold(text)
        if key and value is not None:
            spec[key] = value
        agg = _detect_agg(text, default="distribution" if "最常见" in text else "list")
        if key:
            agg = "count" if re.search(r"(样品|文献|记录|多少|几条|几个)数?", text) else "list"
        spec["agg"] = agg
        if agg == "distribution":
            spec["limit"] = _extract_count(text) or 10
        elif agg in ("max", "min", "list"):
            spec["limit"] = 1 if agg in ("max", "min") else _extract_count(text) or 10
        notes.append(f"识别为工艺参数查询：{parameter}")
        return spec, notes

    property_name = properties[0] if properties else None
    if property_name is None:
        if "强度" in text:
            property_name = "抗拉强度"
            notes.append("未指明强度类型，已按抗拉强度处理")
        else:
            raise QueryError(
                "UnrecognizedQuestion",
                "无法从问题中识别牌号、性能、元素或工艺参数。",
                "请改用 query 规格或 sql。若只给牌号，还需指明性能"
                "（抗拉强度/屈服强度/伸长率/抗压强度/硬度），例如 "
                "6082 抗拉强度平均多少；成分类可问 成分里 Si 含量最高；"
                "工艺类可问 时效温度最常见的三个取值。",
            )

    temperatures = _extract_temperatures(text)
    temperature: Any = "room"
    if "高温" in text or "热拉伸" in text or "测试温度" in text:
        temperature = "high"
    elif temperatures:
        temperature = "high" if temperatures[0] >= 200 else temperatures[0]

    spec = {"kind": "property", "property": property_name, "brands": brands,
            "states": states, "temperature": temperature}
    key, value = _extract_threshold(text)
    if key and value is not None:
        spec[key] = value

    agg = _detect_agg(text, default="list")
    group_by = "none"
    if re.search(r"(几种|哪些|什么|何种)状态|状态(有|包括|分布)", text) and agg in ("count", "list"):
        agg, group_by = "group_summary", "state"
        notes.append("询问状态种类，按状态分组统计")
    elif len(states) >= 2:
        agg, group_by = "group_summary", "state"
        notes.append("检测到多个状态，按状态分组对比")
    elif len(brands) >= 2:
        agg, group_by = "group_summary", "brand"
    elif temperature == "high" and len(temperatures) >= 2:
        agg, group_by = "group_summary", "temperature"
        notes.append("检测到多个测试温度，按测试温度分组")
    if agg == "distribution" and group_by == "none":
        group_by = "unit" if property_name == "硬度" else "none"
        if group_by == "none":
            notes.append("数值分布按取值统计")
    spec["agg"] = agg
    if group_by != "none":
        spec["group_by"] = group_by
    if temperatures and temperature == "high":
        notes.append("识别测试温度：" + "、".join(f"{t:g}" for t in temperatures) + " ℃")
    if agg in ("max", "min"):
        spec["limit"] = 1
    elif agg == "list":
        spec["limit"] = _extract_count(text) or 10
    elif agg == "distribution":
        spec["limit"] = _extract_count(text) or 10
    notes.append(f"识别性能：{property_name}，聚合：{agg}")
    return spec, notes


def _detect_agg(text: str, default: str = "list") -> str:
    if "平均" in text or "均值" in text or "mean" in text.lower():
        return "avg"
    if re.search(r"最(高|大|厚|长|宽|快|深|重)", text) or "峰值" in text:
        return "max"
    if re.search(r"最(低|小|薄|短|窄|慢|浅|轻)", text):
        return "min"
    if "最常见" in text or "分布" in text or "频次" in text or "统计" in text:
        return "distribution"
    if re.search(r"(几|多少)(条|个|篇|种|次|份)", text):
        return "count"
    if re.search(r"(记录|样品|文献|材料|数据)(总)?数", text):
        return "count"
    if "数量" in text or "计数" in text:
        return "count"
    return default


# --------------------------------------------------------------------------
# 结果组装与公共 API
# --------------------------------------------------------------------------

def _ok_result(mode: str, *, spec: dict | None = None, sql: str | None = None,
               columns: list[str] | None = None, rows: list[dict] | None = None,
               sample_size: int | None = None, statistics: dict | None = None,
               scope: dict | None = None, boundary: list[dict] | None = None,
               evidence: list[dict] | None = None, notes: list[str] | None = None,
               warnings: list[str] | None = None, dic: Dictionary | None = None) -> dict:
    rows = rows or []
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "ok",
        "skill_id": SKILL_ID,
        "data": {
            "mode": mode,
            "query_spec": spec,
            "sql": sql,
            "columns": columns or [],
            "rows": rows,
            "row_count": len(rows),
            "sample_size": sample_size,
            "statistics": statistics,
            "scope": scope,
            "boundary": boundary or [],
            "notes": notes or [],
            "database": _db_info(dic),
        },
        "evidence": evidence or [],
        "warnings": warnings or [],
    }


def _error_result(mode: str, error: QueryError, dic: Dictionary | None = None) -> dict:
    try:
        database = _db_info(dic)
    except Exception:
        database = {"file": DB_FILENAME, "size_bytes": 0, "facts": 0,
                    "documents": 0, "samples": 0, "sha256": ""}
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "error",
        "skill_id": SKILL_ID,
        "data": {
            "mode": mode,
            "query_spec": None,
            "sql": None,
            "columns": [],
            "rows": [],
            "row_count": 0,
            "sample_size": None,
            "statistics": None,
            "scope": None,
            "boundary": [],
            "notes": [],
            "database": database,
        },
        "evidence": [],
        "warnings": [],
        "error": {"code": error.code, "message": error.message,
                  **({"hint": error.hint} if error.hint else {})},
    }


def query_database(question: str | None = None, sql: str | None = None,
                   query: dict | None = None, mode: str = "auto",
                   max_rows: int = MAX_ROWS_DEFAULT,
                   db_path: str | Path | None = None) -> dict:
    """只读查询铝合金数据库，返回数值、样本数、出处与告警。

    Args:
        question: 中文自然语言问题，例如“6082 抗拉强度平均多少”。
        sql: 单条只读 SELECT，例如 "SELECT 数值,文献编号,出处 FROM v_性能_室温 ..."。
        query: 规范化查询规格（推荐），例如 {"kind":"property","property":"抗拉强度",
               "agg":"avg","brand":"6082"}。
        mode: auto / question / sql / spec。auto 依次使用 query、sql、question。
        max_rows: 最多返回行数，1 到 500。
        db_path: 可选数据库路径覆盖。
    """
    try:
        if isinstance(max_rows, bool) or not isinstance(max_rows, int) or not 1 <= max_rows <= MAX_ROWS_LIMIT:
            raise QueryError("InvalidArgument", f"max_rows 必须是 1 到 {MAX_ROWS_LIMIT} 的整数。")
        path = Path(db_path).expanduser().resolve() if db_path else resolve_database()
        if not path.is_file():
            raise QueryError("DatabaseNotFound", f"数据库不存在：{path}")
        dic = load_dictionary(path)

        chosen = mode
        if mode == "auto":
            chosen = "spec" if query is not None else "sql" if sql is not None else "question"
        if chosen not in ("spec", "sql", "question"):
            raise QueryError("InvalidArgument", "mode 只能是 auto/spec/sql/question。")

        if chosen == "sql":
            if not sql:
                raise QueryError("InvalidArgument", "mode=sql 时必须提供 sql。")
            prepared = prepare_sql(sql)
            result = execute_sql(prepared, max_rows, dic)
            warnings = _warnings_for_sql(prepared, result["columns"], result["rows"], dic)
            if result["truncated"]:
                warnings.append(f"结果超过 max_rows={max_rows}，已截断。")
            evidence = _evidence_from_rows(result["rows"])
            return _ok_result("sql", sql=prepared, columns=result["columns"],
                              rows=result["rows"], statistics=_statistics_from_sql(
                                  result["columns"], result["rows"]),
                              evidence=evidence, warnings=warnings, dic=dic)

        notes: list[str] = []
        if chosen == "question":
            if not question or not question.strip():
                raise QueryError("InvalidArgument", "mode=question 时必须提供 question。")
            raw_spec, notes = route_question(question, dic)
        else:
            if query is None:
                raise QueryError("InvalidArgument", "mode=spec 时必须提供 query。")
            raw_spec = query

        spec = normalize_spec(raw_spec, dic)
        result = execute_spec(spec, max_rows, dic)
        warnings = _base_warnings(result["sample_size"], result["row_count"])
        warnings.extend(result["warnings"])
        seen: set[str] = set()
        deduped = []
        for warning in warnings:
            if warning not in seen:
                seen.add(warning)
                deduped.append(warning)
        return _ok_result("question" if chosen == "question" else "spec", spec=spec,
                          notes=notes,
                          columns=result["columns"], rows=result["rows"],
                          sample_size=result["sample_size"],
                          statistics=result["statistics"], scope=result["scope"],
                          boundary=result["boundary"], evidence=result["evidence"],
                          warnings=deduped, dic=dic)
    except QueryError as exc:
        return _error_result(mode, exc)
    except FileNotFoundError as exc:
        return _error_result(mode, QueryError("DatabaseNotFound", str(exc)))
    except sqlite3.Error as exc:
        return _error_result(mode, QueryError("DatabaseError", f"数据库访问失败：{exc}"))
    except Exception as exc:  # 保持 Skill 契约：任何异常都返回结构化错误。
        return _error_result(mode, QueryError(type(exc).__name__, str(exc)))


def _evidence_from_rows(rows: list[dict]) -> list[dict]:
    evidence = []
    for row in rows[:20]:
        document = row.get("文献编号")
        location = row.get("出处")
        if not document and not location:
            continue
        value = row.get("数值")
        if value is None:
            value = row.get("数值文本")
        evidence.append({
            "kind": "measurement",
            "source": " · ".join(part for part in (document, location) if part),
            "value": value,
            "unit": row.get("单位"),
            "document_id": document,
            "location": location,
            "sample_id": row.get("样品ID"),
        })
    return evidence


def query_alloy_database(question: str | None = None, sql: str | None = None,
                         query: dict | None = None, mode: str = "auto",
                         max_rows: int = MAX_ROWS_DEFAULT) -> dict:
    """只读查询本地铝合金结构化数据库。

    优先使用 query 规格（一次成功、不会写错视图/牌号/温度口径）；
    也支持中文 question 或已生成的单条 SELECT。

    Args:
        question: 中文问题，如“6082 抗拉强度平均多少”。
        sql: 单条只读 SELECT。
        query: 查询规格，如 {"kind":"property","property":"抗拉强度","agg":"avg","brand":"6082"}。
        mode: auto/spec/sql/question。
        max_rows: 1-500。
    """
    return query_database(question=question, sql=sql, query=query, mode=mode,
                          max_rows=max_rows)


INPUT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "query": {"type": "object"},
        "sql": {"type": "string", "minLength": 1},
        "question": {"type": "string", "minLength": 1},
        "mode": {"type": "string", "enum": ["auto", "spec", "sql", "question"],
                 "default": "auto"},
        "max_rows": {"type": "integer", "minimum": 1, "maximum": MAX_ROWS_LIMIT,
                     "default": MAX_ROWS_DEFAULT},
        "message": {"type": "string", "minLength": 1},
        "scenario": {"type": "string"},
        "goals": {"type": "object"},
        "round": {"type": "integer", "minimum": 1},
        "previous": {"type": "array"},
    },
    "anyOf": [
        {"required": ["query"]},
        {"required": ["sql"]},
        {"required": ["question"]},
        {"required": ["message"]},
    ],
}

TOOL_SPECS = [{
    "name": "query_alloy_database",
    "description": "只读查询铝合金结构化数据库（成分/性能/工艺），返回数值、样本数、出处证据与口径告警。",
    "parameters": INPUT_SCHEMA,
}]


def get_tools() -> list:
    return [query_alloy_database]


async def handle(payload: dict) -> dict:
    """alloy-agent Registry 适配器；不调用任何生成式模型。"""
    if not isinstance(payload, dict):
        raise QueryError("InvalidPayload", "payload 必须为对象。")
    allowed = set(INPUT_SCHEMA["properties"])
    unknown = set(payload) - allowed
    if unknown:
        raise QueryError("InvalidPayload", f"包含不支持的输入字段：{', '.join(sorted(unknown))}")
    question = payload.get("question")
    if not question and payload.get("message") and payload.get("mode") in (None, "auto"):
        question = payload["message"]
    result = await asyncio.to_thread(
        query_database,
        question,
        payload.get("sql"),
        payload.get("query"),
        payload.get("mode") or "auto",
        payload.get("max_rows") or MAX_ROWS_DEFAULT,
    )
    return result
