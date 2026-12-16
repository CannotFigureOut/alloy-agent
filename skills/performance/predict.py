"""V21 input checks, extrapolation warnings and point predictions."""
import math

from .features import CATEGORIES, ELEMENTS, FIELDS
from .kernel import BLEND, estimate, load

NUMERIC = set(
    ELEMENTS
    + "ss ssmin age hours stretch age2 hours2 age3 hours3 na_days die_C gate_ms pour_C cooling build_C cryo_h power scan_speed layer_um hatch_um scan_deg wall_mm peak_C rate_Cps powder_h".split()
)
TEXT = CATEGORIES + ["quality", "arc_mode", "context_extra"]
EXTRA = {
    "route": {"forge"},
    "process": {"forging", "afsd", "thermal_cycle"},
    "state": {"thermal_cycle"},
    "direction": {"top_transverse", "bottom_transverse"},
}


def normalize(inputs, mode):
    if mode not in ("chem", "full") or not isinstance(inputs, dict):
        raise ValueError("需要字典输入及 full 或 chem 模式。")
    row = {key: None for key in NUMERIC}
    row.update({key: "unknown" for key in TEXT}, quality="")
    seen = set()
    for key, value in inputs.items():
        field = key.lower() if isinstance(key, str) and key.lower() in ELEMENTS else key
        if field not in row or field in seen:
            raise ValueError(f"未知或重复字段：{key}")
        seen.add(field)
        if field in TEXT:
            if not isinstance(value, str):
                raise ValueError(f"{key} 必须是文本。")
        elif value is not None:
            if type(value) not in (float, int) or not math.isfinite(value) or value < 0:
                raise ValueError(f"{key} 需为非负有限数，未知请用 null。")
            if field not in ELEMENTS and field not in ("stretch", "cryo_h", "scan_deg") and value == 0:
                raise ValueError(f"{key} 应为正数。")
        row[field] = value
    if sum(row[key] or 0 for key in ELEMENTS) >= 100 or sum((row[key] or 0) > 0 for key in ELEMENTS) < 2:
        raise ValueError("至少需要两个已知正含量合金元素，单位 wt%，总和须小于 100。")
    if mode == "full":
        if not set(CATEGORIES[:4]).issubset(seen):
            raise ValueError("完整模型需要 family、route、process、state；无工艺时请指定 chem。")
        for name in CATEGORIES:
            if row[name] not in load("full")["UTS"][name] and row[name] not in EXTRA.get(name, set()):
                raise ValueError(f"未支持的 {name}：{row[name]}")
        for suffix in ("", "2", "3"):
            if (row["age" + suffix] is None) != (row["hours" + suffix] is None):
                raise ValueError("请成对填写时效温度和时长，或将两项都留空。")
        if any(
            (row[key] or 0) > limit
            for key, limit in [
                ("ss", 650),
                ("stretch", 100),
                ("ssmin", 10000),
                ("age", 500),
                ("age2", 500),
                ("age3", 500),
                ("hours", 10000),
                ("hours2", 10000),
                ("hours3", 10000),
            ]
        ):
            raise ValueError("热处理或预拉伸超出试算支持范围，请核对单位。")
    return row


def applicability(row, mode):
    support = load("support")["rows"]
    warnings = ["伸长率为混合文献口径，非统一标距；预测不能证明部件达标。"]
    if mode == "chem":
        ref = "chem_eligible"
        warnings.append("纯成分模型忽略全部工艺和状态，仅用于粗筛。")
        relevant = [item for item in support if sum((item[key] or 0) > 0 for key in ELEMENTS) >= 2]
        fields = ELEMENTS
    else:
        family, route, process = row["family"], row["route"], row["process"]
        relevant = [item for item in support if item["family"] == family and item["route"] == route]
        label = "other"
        if family == "6xxx" and route in ("sheet", "extrusion"):
            label = route
        if (
            family == "Al-Si"
            and route == "cast"
            and process in ("hpdc", "cpc")
            and row["mg"] is not None
            and row["si"] is not None
        ):
            label = process
            relevant = [item for item in relevant if item["route_class"] == label]
        ref = "route_" + label
        fields = FIELDS
        if label == "other":
            warnings.append("未单独验证该路线，误差参考来自异质的其他路线，不能当作该路线精度。")
        if label == "hpdc":
            warnings.append("高压压铸的 7 个实测高伸长样品均未命中，不用作 12% 过线筛选。")
        if len({item["foldblock"] for item in relevant}) < 3:
            warnings.append("同类来源不足 3 组，外推风险高。")
        if not any(
            item["state"] == row["state"] and item["process"] == row["process"] for item in relevant
        ):
            warnings.append("该路线下没有同工艺、同状态的伸长率训练样品。")
    outside = []
    for key in fields:
        if key not in NUMERIC or row[key] is None:
            continue
        values = [item[key] for item in relevant if item[key] is not None]
        if not values or row[key] < min(values) - 1e-9 or row[key] > max(values) + 1e-9:
            outside.append(key)
    if outside:
        warnings.append("同类训练范围外或未记录：" + ", ".join(outside))
    if any(all(item[key] == row[key] for key in fields) for item in relevant):
        warnings.append("可见输入与伸长率训练样品相同，不能作为独立验证。")
    return (
        dict(
            el_reference=ref,
            el_mae_pp=load("support")["el_mae_pp"][ref],
            el_source_blocks=len({item["foldblock"] for item in relevant}),
            outside=outside,
        ),
        warnings,
    )


def predict(inputs, mode="full"):
    row = normalize(inputs, mode)
    support, warnings = applicability(row, mode)
    if mode == "full" and any(row[key] in values for key, values in EXTRA.items()):
        warnings.append("该类别未进入新版抗拉核模型训练，仅供外推检查。")
    output = {target: estimate(row, target, mode) for target in BLEND}
    if not all(math.isfinite(v) for v in output.values()):
        raise ValueError("数值超出模型计算范围，请检查单位。")
    if not 0 < output["YS"] <= output["UTS"] or not 0 < output["EL"] < 100:
        warnings.append("强度关系或伸长率异常，请勿使用。")
    return dict(
        version="V21-experimental",
        mode=mode,
        pred=output,
        units={"EL": "%", "UTS": "MPa", "YS": "MPa"},
        support=support,
        warnings=warnings,
        experiment_verified=False,
    )
