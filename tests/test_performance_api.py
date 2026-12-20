"""Exercise the real planner, confirmation, registry and stored result without a live LLM."""
import json
import time
import pytest

from fastapi.testclient import TestClient
from app import main, config
from app.model import CompatibleBackend
from app.storage import Store


@pytest.mark.parametrize("follow_up_fails", [False, True])
def test_confirmed_prediction(tmp_path, monkeypatch, follow_up_fails):
    monkeypatch.setattr(main, "store", Store(tmp_path / "run.db"))
    monkeypatch.setattr(
        config, "model_settings", config.ModelSettings("https://example.invalid", "test", "test")
    )
    calls = []

    async def complete(self, messages, max_tokens=1200):
        context = json.loads(messages[-1]["content"])
        if "editable" in context:
            assert "按目标性能逆向设计" in context["skill"]["instructions"]
            assert "input_schema" in context["skill"]
            assert "skill_result" not in context
            calls.append("prepare")
            return "{}"
        if context.get("execution"):
            assert context["execution"]["results"][0]["status"] == "ok"
            calls.append("follow_up")
            if follow_up_fails:
                raise TimeoutError("offline model timeout")
            return json.dumps({"kind": "chat", "reply": "本次性能预测已完成。", "candidates": []})
        if "agents" in context:
            catalog = {item["id"]: item for item in context["agents"]}
            assert catalog["performance"]["status"] == "ready"
            calls.append("plan")
            return json.dumps(
                {
                    "kind": "workflow",
                    "reply": "按给定成分和工艺计算。",
                    "candidates": [
                        {"name": "正向预测", "reason": "已有完整输入", "steps": ["performance"], "rounds": 1}
                    ],
                }
            )
        raise AssertionError("性能技能已经返回摘要")

    monkeypatch.setattr(CompatibleBackend, "complete", complete)
    with TestClient(main.app) as client:
        sid = client.post("/api/sessions", json={"title": "性能预测"}).json()["id"]
        message = (
            "预测 6xxx 挤压 人工时效 Mg=0.824 Si=0.862 Cu=0.330 Mn=0.548 Fe=0.21 Cr=0.06 "
            "固溶温度=530℃ 固溶时长=120min 时效温度=140℃ 时效时长=10h"
        )
        plan = client.post("/api/plans", json={"session_id": sid, "message": message})
        assert plan.status_code == 201, plan.text
        pid = plan.json()["id"]
        cid = plan.json()["candidates"][0]["id"]
        response = client.post(f"/api/plans/{pid}/confirm", json={"candidate_id": cid})
        assert response.status_code == 202
        rid = response.json()["id"]
        for _ in range(200):
            run = client.get(f"/api/runs/{rid}").json()
            if run["status"] != "running":
                break
            time.sleep(0.025)
        assert run["status"] == "completed"
        assert calls == ["plan", "prepare", "follow_up"]
        step = run["result"]["outputs"][0]
        assert step["skill_id"] == "performance"
        assert step["result"]["status"] == "ok"
        assert round(step["result"]["data"]["pred"]["EL"], 2) == 16.14
        assert "345.75 MPa" in run["result"]["conclusion"]
        assert run["result"]["next_steps"]
