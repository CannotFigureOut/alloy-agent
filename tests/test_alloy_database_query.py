"""alloy-database-query skill：10 题基准 + 只读守卫 + 口径告警。"""

import asyncio
import importlib
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "alloy-database-query"
skill = importlib.import_module("skills.alloy-database-query.alloy_database_query")


def ask(question):
    return skill.query_database(question=question)


def run(spec):
    return skill.query_database(query=spec)


def test_database_is_bundled():
    dic = skill.load_dictionary()
    assert dic.path == REPO_ROOT / "data" / "alloy.db"
    assert (dic.facts, dic.documents, dic.samples) == (6215, 250, 865)


@pytest.mark.parametrize("question,key,expected", [
    ("6082 抗拉强度最高多少，来自哪篇", "数值", 416.0),
    ("6082 抗拉强度平均多少，几条数据", "平均值", 323.0),
    ("6061 抗拉强度有几条", "记录数", 5),
    ("7075 抗拉强度最高多少", "数值", 571.0),
    ("成分里 Si 含量最高的材料", "数值", 12.1),
    ("固溶温度高于 500 度的样品数", "记录数", 19),
])
def test_benchmark_scalar_questions(question, key, expected):
    result = ask(question)
    assert result["status"] == "ok", result.get("error")
    row = result["data"]["rows"][0]
    assert row[key] == expected
    assert result["data"]["sample_size"] >= 1


def test_benchmark_highest_answer_is_traceable():
    result = ask("6082 抗拉强度最高多少，来自哪篇")
    row = result["data"]["rows"][0]
    assert row["文献编号"] == "P11"
    assert row["出处"]
    assert result["evidence"][0]["document_id"] == "P11"


def test_benchmark_average_reports_sample_size():
    result = ask("6082 抗拉强度平均多少，几条数据")
    stats = result["data"]["statistics"]
    assert (stats["count"], stats["avg"], stats["min"], stats["max"]) == (35, 323.0, 171.0, 416.0)


def test_benchmark_state_comparison():
    result = ask("T6 与挤压态的屈服强度均值")
    rows = {row["分组"]: row for row in result["data"]["rows"]}
    assert (rows["T6"]["样本数"], rows["T6"]["平均值"]) == (80, 313.8)
    assert (rows["挤压态"]["样本数"], rows["挤压态"]["平均值"]) == (25, 298.7)


def test_benchmark_high_temperature_split():
    result = ask("6082 在 300/400 ℃ 的强度")
    rows = {row["分组"]: row for row in result["data"]["rows"]}
    assert (rows[300.0]["样本数"], rows[300.0]["最小值"], rows[300.0]["最大值"]) == (9, 114.0, 163.0)
    assert (rows[400.0]["样本数"], rows[400.0]["最小值"], rows[400.0]["最大值"]) == (6, 42.0, 56.0)
    assert any("高温" in warning for warning in result["warnings"])


def test_benchmark_most_common_process_values():
    result = ask("时效温度最常见的三个取值")
    rows = result["data"]["rows"]
    assert [(row["取值"], row["条数"]) for row in rows] == [(175.0, 20), (190.0, 8), (160.0, 4)]


def test_benchmark_cooccurrence_is_document_level():
    result = ask("同时有抗拉强度和伸长率的文献数")
    assert result["data"]["rows"] == [{"文献数": 85}]
    assert result["data"]["sample_size"] == 85


def test_benchmark_composition_top_material():
    result = ask("成分里 Si 含量最高的材料")
    row = result["data"]["rows"][0]
    assert (row["材料"], row["数值"], row["文献编号"]) == ("AlSi12(Fe)-铸态", 12.1, "P2")


def test_room_temperature_view_is_not_contaminated_by_high_temperature():
    """6082 抗拉：正确室温口径 35 条 / 323.0，v_性能 全量会混成 53 条 / 244.2。"""
    spec = {"kind": "property", "property": "抗拉强度", "agg": "avg", "brand": "6082"}
    assert run(spec)["data"]["statistics"]["count"] == 35

    leaky = skill.query_database(
        sql="SELECT COUNT(*) AS n, ROUND(AVG(数值),1) AS avg FROM v_性能 "
            "WHERE 属性名='抗拉强度' AND 材料 LIKE '6082%'")
    assert (leaky["data"]["rows"][0]["n"], leaky["data"]["rows"][0]["avg"]) == (53, 244.2)
    assert any("v_性能" in warning for warning in leaky["warnings"])


def test_family_match_covers_standard_designations():
    prefix = run({"kind": "property", "property": "抗拉强度", "agg": "max",
                  "brand": "7075", "limit": 1})
    family = run({"kind": "property", "property": "抗拉强度", "agg": "max",
                  "brand": "7075", "brand_match": "family", "limit": 1})
    assert prefix["data"]["sample_size"] == 5
    assert prefix["data"]["rows"][0]["数值"] == 571.0
    assert family["data"]["sample_size"] == 62
    assert family["data"]["rows"][0]["数值"] == 676.4
    assert any("brand_match=family" in warning for warning in prefix["warnings"])


def test_question_family_keyword_switches_to_family_match():
    result = ask("7075 全族抗拉强度最高多少")
    assert result["data"]["query_spec"]["brand_match"] == "family"
    assert result["data"]["rows"][0]["数值"] == 676.4
    assert result["data"]["sample_size"] == 62


def test_spec_mode_matches_question_mode():
    spec = {"kind": "property", "property": "伸长率", "agg": "avg", "brand": "6082"}
    assert run(spec)["data"]["statistics"] == ask("6082 伸长率平均多少")["data"]["statistics"]


def test_hardness_must_be_split_by_unit():
    result = run({"kind": "property", "property": "硬度", "agg": "avg"})
    assert result["data"]["query_spec"]["agg"] == "group_summary"
    assert result["data"]["query_spec"]["group_by"] == "unit"
    units = {row["分组"] for row in result["data"]["rows"]}
    assert {"HV", "VHN"} <= units
    assert any("单位不统一" in warning for warning in result["warnings"])

    single = run({"kind": "property", "property": "硬度", "agg": "avg", "unit": "HV"})
    assert single["data"]["row_count"] == 1
    assert single["data"]["rows"][0]["平均值"] == 112.2


def test_text_process_parameter_requires_text_aggregation():
    bad = run({"kind": "process", "parameter": "时效路线", "agg": "max"})
    assert bad["status"] == "error"
    assert bad["error"]["code"] == "TextParameter"
    good = run({"kind": "process", "parameter": "时效路线", "agg": "distribution", "limit": 3})
    assert good["status"] == "ok" and good["data"]["row_count"] == 3
    assert good["data"]["rows"][0] == {"取值": "T6", "条数": 8}


def test_unknown_brand_and_property_give_actionable_hints():
    brand = run({"kind": "property", "property": "抗拉强度", "agg": "max", "brand": "6083"})
    assert brand["status"] == "error" and brand["error"]["code"] == "UnknownBrand"
    assert "6082" in brand["error"]["hint"]

    prop = run({"kind": "property", "property": "疲劳强度"})
    assert prop["status"] == "error" and prop["error"]["code"] == "UnsupportedValue"
    assert "抗拉强度" in prop["error"]["hint"]

    typo = run({"kind": "property", "property": "抗拉强度", "agg": "avg", "branddd": "6082"})
    assert typo["status"] == "error" and typo["error"]["code"] == "UnknownSpecField"


def test_empty_result_is_reported_not_invented():
    result = run({"kind": "composition", "element": "Be", "agg": "max",
                  "brand": "6082", "limit": 1})
    assert result["status"] == "ok"
    assert result["data"]["rows"] == []
    assert result["data"]["sample_size"] == 0
    assert any("没有该数据" in warning for warning in result["warnings"])


def test_small_sample_warning():
    result = ask("6061 抗拉强度有几条")
    assert any("样本量" in warning for warning in result["warnings"])


@pytest.mark.parametrize("sql,code", [
    ("DELETE FROM facts", "NotReadOnly"),
    ("SELECT 数值 FROM v_性能_室温; SELECT 1", "MultipleStatements"),
    ("SELECT name FROM sqlite_master", "ForbiddenObject"),
    ("SELECT 数值 FROM facts_v2", "SqlRejected"),
    ("SELECT bad_column FROM v_性能_室温", "SqlRejected"),
])
def test_sql_guard(sql, code):
    result = skill.query_database(sql=sql)
    assert result["status"] == "error"
    assert result["error"]["code"] == code


def test_sql_column_error_hint_lists_view_columns():
    result = skill.query_database(sql="SELECT tensile FROM v_性能_室温")
    assert "文献编号" in result["error"]["hint"]


def test_sql_mode_returns_rows_and_provenance():
    result = skill.query_database(
        sql="SELECT 数值, 文献编号, 出处 FROM v_性能_室温 "
            "WHERE 材料 LIKE '6082%' AND 属性名='抗拉强度' ORDER BY 数值 DESC LIMIT 1")
    assert result["data"]["rows"][0]["数值"] == 416.0
    assert result["evidence"][0]["document_id"] == "P11"


def test_sql_like_filter_is_allowed():
    result = skill.query_database(
        sql="SELECT COUNT(*) AS n FROM v_性能_室温 WHERE 材料 LIKE '6061%' "
            "AND 属性名='抗拉强度'")
    assert result["status"] == "ok"
    assert result["data"]["rows"] == [{"n": 5}]


def test_sql_truncation_warning():
    result = skill.query_database(sql="SELECT 数值 FROM v_性能_室温", max_rows=5)
    assert result["data"]["row_count"] == 5
    assert any("截断" in warning for warning in result["warnings"])


def test_manifest_schemas_validate_handler_output():
    manifest = json.loads((SKILL_DIR / "manifest.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(manifest["input_schema"])
    Draft202012Validator.check_schema(manifest["output_schema"])
    output = Draft202012Validator(manifest["output_schema"])

    payloads = [
        {"query": {"kind": "property", "property": "抗拉强度", "agg": "avg", "brand": "6082"}},
        {"query": {"kind": "property", "property": "抗拉强度", "agg": "max",
                   "brand": "6082", "limit": 2}},
        {"query": {"kind": "property", "property": "屈服强度", "agg": "list", "limit": 2}},
        {"query": {"kind": "property", "property": "硬度", "agg": "group_summary",
                   "group_by": "unit", "limit": 3}},
        {"query": {"kind": "composition", "element": "Si", "agg": "max", "limit": 1}},
        {"query": {"kind": "process", "parameter": "最终人工时效保温温度",
                   "agg": "distribution", "limit": 2}},
        {"query": {"kind": "process", "parameter": "时效路线", "agg": "list", "limit": 2}},
        {"query": {"kind": "cooccurrence", "properties": ["抗拉强度", "伸长率"]}},
        {"query": {"kind": "composition", "element": "Be", "brand": "6082"}},
        {"sql": "SELECT 数值 FROM v_性能_室温 LIMIT 1"},
        {"message": "成分里 Si 含量最高的材料"},
        {"query": {"kind": "property", "property": "抗拉强度", "brand": "6083"}},
        {"query": {"kind": "process", "parameter": "时效路线", "agg": "avg"}},
        {"sql": "DROP TABLE facts"},
    ]
    for payload in payloads:
        result = asyncio.run(skill.handle(payload))
        assert list(output.iter_errors(result)) == [], payload


def test_registry_integration():
    from app.registry import Registry
    registry = Registry()
    payload = {"scenario": "", "goals": {}, "message": "6082 抗拉强度平均多少",
               "round": 1, "previous": []}
    result = asyncio.run(registry.execute("alloy-database-query", payload))
    assert result["status"] == "ok"
    assert result["data"]["statistics"]["avg"] == 323.0


def test_workflow_executes_the_skill_as_a_step(tmp_path):
    from app.registry import Registry
    from app.schemas import RunInput
    from app.storage import Store
    from app.workflow import run_workflow

    store = Store(tmp_path / "workflow.db")
    session = store.session("S")
    request = RunInput(session_id=session, message="6082 抗拉强度平均多少，几条数据").model_dump()
    request["steps"] = ["alloy-database-query"]
    request["rounds"] = 1
    run_id = store.create_run(session, request)
    asyncio.run(run_workflow(store, Registry(), run_id, request, "demo"))

    data = store.run(run_id)
    assert data["status"] == "completed"
    result = data["result"]["outputs"][0]["result"]
    assert result["status"] == "ok"
    assert result["data"]["statistics"]["count"] == 35


def test_composition_without_element_lists_detail():
    result = run({"kind": "composition", "brand": "6082", "agg": "list", "limit": 5})
    assert result["status"] == "ok"
    assert result["data"]["row_count"] == 5
    assert result["data"]["sample_size"] == 535
    assert {"元素", "材料", "数值", "文献编号"} <= set(result["data"]["rows"][0])

    counted = run({"kind": "composition", "brand": "6082", "agg": "count"})
    assert counted["data"]["rows"][0]["元素数"] == 9

    bad = run({"kind": "composition", "brand": "6082", "agg": "avg"})
    assert bad["status"] == "error" and bad["error"]["code"] == "InvalidSpec"
    assert "element" in bad["error"]["message"]


def test_question_paraphrases_route_correctly():
    assert ask("Mg 在 7075 里最高多少")["data"]["rows"][0]["数值"] == 2.49
    assert ask("6082 的成分是什么")["data"]["query_spec"]["kind"] == "composition"

    states = ask("6061铝合金抗拉强度有几种状态")
    assert states["data"]["query_spec"]["group_by"] == "state"
    assert states["data"]["rows"][0]["分组"] == ""


def test_short_letter_digit_brand_is_detected():
    result = ask("A357 硬度最高是多少")
    assert result["data"]["query_spec"]["brands"] == ["A357"]
    assert result["data"]["sample_size"] >= 1


def test_superlative_wording_for_non_strength_parameters():
    result = ask("层厚最厚的是多少")
    spec = result["data"]["query_spec"]
    assert spec["parameter"] == "铺粉层厚" and spec["agg"] == "max"
    assert result["data"]["rows"][0]["数值"] == 60.0


def test_brand_only_question_asks_for_a_property():
    result = ask("6061 有几条数据")
    assert result["status"] == "error" and result["error"]["code"] == "UnrecognizedQuestion"
    assert "抗拉强度" in result["error"]["hint"]
