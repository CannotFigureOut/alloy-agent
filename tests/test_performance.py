"""Offline integration and parity checks against stored AlloyPilot V21 / V22.1 outputs."""
import asyncio
import json
import math

import pytest

from app.registry import Registry
from app.storage import Store
from app.workflow import run_workflow

D1447 = {
    "Mg": 0.824,
    "Si": 0.862,
    "Cu": 0.33,
    "Mn": 0.548,
    "Fe": 0.21,
    "Cr": 0.06,
    "family": "6xxx",
    "route": "extrusion",
    "process": "extrusion",
    "state": "artificial_aged",
    "ss": 530,
    "ssmin": 120,
    "age": 140,
    "hours": 10,
}
EXPECTED = {"UTS": 345.748090, "YS": 309.557986, "EL": 16.138376}
MESSAGE = (
    "预测 6xxx 挤压 人工时效 Mg=0.824% Si=0.862 Cu=0.330 Mn=0.548 Fe=0.21 Cr=0.06 "
    "固溶温度=530℃ 固溶时长=120min 时效温度=140℃ 时效时长=10h"
)


def execute(**payload):
    return asyncio.run(Registry().execute("performance", payload))


def request(message, **kwargs):
    return dict(scenario="", message=message, goals={}, round=1, previous=[]) | kwargs


def test_direct_call_and_explicit_targets():
    r = execute(input=D1447, goals={"tensile": 320, "elongation": 17})
    assert r["skill_id"] == "performance" and r["status"] == "ok"
    data = r["data"]
    assert data["pred"] == pytest.approx(EXPECTED, abs=1e-6)
    assert data["experiment_verified"] is False
    assert data["units"] == {"UTS": "MPa", "YS": "MPa", "EL": "%"}
    assert data["support"]["el_mae_pp"] == pytest.approx(3.683466532)
    assert set(data["comparison"]) == {"UTS", "EL"}
    assert data["comparison"]["UTS"]["above"] and not data["comparison"]["EL"]["above"]
    assert sum(e["kind"] == "prediction" for e in r["evidence"]) == 3
    assert sum(e["kind"] == "target" for e in r["evidence"]) == 2
    other = execute(input=D1447, goals={"tensile": data["pred"]["UTS"]})["data"]
    assert other["pred"] == data["pred"] and not other["comparison"]["UTS"]["above"]
    assert execute(input={**D1447, "hours": 6})["data"]["pred"]["EL"] == pytest.approx(17.31, abs=0.01)


@pytest.mark.parametrize(
    "message", [MESSAGE, "帮我预测 " + json.dumps(D1447), json.dumps({"mode": "full", "input": D1447})]
)
def test_workflow_message(message):
    result = execute(**request(message))
    assert result["data"]["input_source"] == "message"
    assert result["data"]["pred"] == pytest.approx(EXPECTED, abs=1e-6)
    assert result["data"]["comparison"] == {}


def test_previous_is_explicit_current_round_only():
    previous = [
        {
            "round": 1,
            "skill_id": "process",
            "result": {"status": "ok", "data": {"performance_input": {"input": D1447}}},
        }
    ]
    assert execute(**request("复评", previous=previous))["data"]["pred"] == pytest.approx(
        EXPECTED, abs=1e-6
    )
    assert execute(**request("复评", previous=previous, round=2))["status"] == "needs_input"
    assert execute(**request("Cu≤0.30", previous=previous))["status"] == "needs_input"


def test_chemistry_fallback_must_be_explicit():
    assert execute(input={"Mg": 0.8, "Si": 0.9})["status"] == "needs_input"
    result = execute(**request("仅成分 Mg=0.8 Si=0.9"))
    assert result["data"]["pred"] == pytest.approx(
        {"UTS": 290.217909, "YS": 213.142192, "EL": 21.585478}, abs=1e-6
    )
    assert any("粗筛" in w for w in result["warnings"])


def test_casting_risk_and_cross_route_parity():
    result = execute(
        input=dict(
            mg=0.245,
            si=8.251,
            cu=0.0055,
            mn=0.3395,
            zn=0.01,
            fe=0.22,
            cr=0.13,
            family="Al-Si",
            route="cast",
            process="hpdc",
            state="unknown",
            context_extra="position_A",
        )
    )
    assert result["data"]["pred"] == pytest.approx(
        {"UTS": 236.947802, "YS": 118.545854, "EL": 8.917949}, abs=1e-6
    )
    assert any("高压压铸" in w for w in result["warnings"])


@pytest.mark.parametrize(
    "bad",
    [
        request("防撞梁 抗拉>320 MPa 屈服>180 MPa 伸长率>12%"),
        request("仅成分 Mg=0.8 Si=0.9 Cu≤0.3"),
        request(MESSAGE.replace("10h", "10min")),
        request('{"mg":0.5,"mg":0.6,"si":0.7}'),
        request("预测 {bad json}"),
        {"input": {**D1447, "mg": 0.9}},
        {"input": {**D1447, "hours": None}},
        {"input": {**D1447, "Mg": -1}},
        {"input": {**D1447, "Cu": 99}},
        {"input": {**D1447, "age": True}},
        {"input": {**D1447, "ss": math.inf}},
        {"input": {**D1447, "Mg": math.nan}},
        {"input": {**D1447, "age": 1200}},
        {"input": {**D1447, "route": "unrecognized"}},
        {"input": D1447, "mode": "chem"},
    ],
)
def test_invalid_or_incomplete_input_has_no_prediction(bad):
    r = execute(**bad)
    assert r["status"] == "needs_input" and r["warnings"]
    assert not r["data"] and not r["evidence"]


@pytest.mark.parametrize("message,status", [(MESSAGE, "ok"), ("想提高强度", "needs_input")])
def test_demo_workflow_summary(tmp_path, message, status):
    store = Store(tmp_path / "performance.db")
    sid = store.session("测试")
    req = {"session_id": sid, "rounds": 1, "steps": ["performance"], "message": message}
    rid = store.create_run(sid, req)
    asyncio.run(run_workflow(store, Registry(), rid, req, "demo"))
    result = store.run(rid)["result"]
    assert result["outputs"][0]["result"]["status"] == status
    assert ("345.75 MPa" if status == "ok" else "请提供") in result["conclusion"]
    assert "尚未实现" not in result["conclusion"]


def test_inverse_workflow_returns_nondominated_reproducible_candidates(tmp_path):
    from itertools import permutations
    from skills.performance.inverse import dominates, OBJECTIVES
    from skills.performance.predict import predict

    store = Store(tmp_path / "inverse.db")
    sid = store.session("逆向设计")
    request = {
        "session_id": sid, "message": (
            '逆向设计 6xxx 挤压 抗拉强度 > 320 MPa 屈服强度 > 280 MPa 伸长率 > 12% '
            '{"inverse":{"bounds":{"fe":[0.04,0.2],"age":[140,175]},"candidate_count":4}}'
        ),
        "steps": ["performance"], "rounds": 1,
    }
    rid = store.create_run(sid, request)
    asyncio.run(run_workflow(store, Registry(), rid, request, "demo"))
    run = store.run(rid)
    assert run["status"] == "completed"
    result = run["result"]["outputs"][0]["result"]
    assert result["status"] == "ok", result["warnings"]
    data = result["data"]
    assert data["targets"] == {"UTS": 320, "YS": 280, "EL": 12}
    assert 1 <= len(data["candidates"]) <= 4
    assert data["pareto_size"] >= len(data["candidates"])
    assert "帕累托候选" in run["result"]["conclusion"]
    scores = []
    for candidate in data["candidates"]:
        row = candidate["input"]
        assert 0.04 <= row["fe"] <= 0.2
        assert 140 <= row["age"] <= 175
        assert candidate["pred"] == predict(row)["pred"]
        assert candidate["meets_targets"] == all(candidate["pred"][key] > value
                                                 for key, value in data["targets"].items())
        scores.append(tuple(candidate["pred"][key] for key in OBJECTIVES))
    assert not any(dominates(left, right) for left, right in permutations(scores, 2))


def test_candidate_request_uses_targets_from_message():
    from skills.performance.engine import inverse_request

    targets = "防撞梁，屈服强度 > 180 MPa，抗拉强度 > 320 MPa，伸长率 > 12%"
    assert inverse_request({"goals": {}, "message": targets + "，给我满足这些指标的候选"}) == (
        {"yield_strength": 180, "tensile": 320, "elongation": 12},
        {"profile": "6xxx-extrusion"},
    )
    assert inverse_request({"goals": {}, "message": targets}) is None
    assert inverse_request({"message": "预测这组成分 Mg=0.8 Si=0.9"}) is None


def test_inverse_rejects_missing_targets_and_unsupported_constraints():
    assert execute(mode="inverse", goals={})["status"] == "needs_input"
    result = execute(mode="inverse", goals={"tensile": 320},
                     inverse={"bounds": {"fe": [0.04, 1]}})
    assert result["status"] == "needs_input"
    assert "训练范围" in result["warnings"][0]
    result = execute(scenario="", goals={}, round=1, previous=[],
                     message="逆向设计高压压铸铝合金 抗拉 > 320 MPa")
    assert result["status"] == "needs_input"
