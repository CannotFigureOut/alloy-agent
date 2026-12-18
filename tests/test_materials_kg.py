from pathlib import Path

import pytest

from skills.materials_kg_skill import library_sync


def test_library_sync_dry_run_uses_semantic_sources(tmp_path):
    (tmp_path / "P002.md").write_text("# 第二篇\n\n正文", encoding="utf-8")
    (tmp_path / "P001.md").write_text("# 第一篇\n\n正文", encoding="utf-8")
    (tmp_path / "ignore.txt").write_text("not markdown", encoding="utf-8")

    result = library_sync.sync_library(tmp_path, limit=1, dry_run=True)

    assert result["discovered"] == 2
    assert result["selected"] == 1
    assert result["papers"] == ["P001"]
    assert result["synced"] == 0


def test_title_from_markdown_and_fallback():
    assert library_sync.title_from_markdown("\n## 6082 铝合金 ##\ntext", "P001") == "6082 铝合金"
    assert library_sync.title_from_markdown("no heading", "P001") == "P001"


def test_library_sync_rejects_invalid_limit(tmp_path):
    with pytest.raises(ValueError):
        library_sync.sync_library(tmp_path, limit=-1, dry_run=True)


def test_adapter_maps_missing_dependency(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import integration

    class Driver:
        def verify_connectivity(self):
            raise RuntimeError("缺少依赖 neo4j")

    monkeypatch.setattr(
        integration,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True),
    )
    monkeypatch.setattr(integration, "get_driver", lambda: Driver())

    result = integration.query_knowledge_graph("6082-T6 强度")

    assert result["status"] == "error"
    assert result["error"]["code"] == "MissingDependency"
    assert "neo4j" not in result["error"]["message"].lower()


def test_adapter_returns_schema_ready_evidence(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import integration

    class Driver:
        def verify_connectivity(self):
            return None

    monkeypatch.setattr(
        integration,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True),
    )
    monkeypatch.setattr(integration, "get_driver", lambda: Driver())
    monkeypatch.setattr(
        integration,
        "rag_query",
        lambda question, top_k: {
            "question": question,
            "answer": "6082-T6 抗拉强度为 310 MPa [来源 1]。",
            "keywords": ["6082-T6", "抗拉强度"],
            "retrieved": 1,
            "method": "fulltext",
            "sources": [{"index": 1, "paper_id": "P001", "title": "示例文献"}],
        },
    )

    result = integration.query_knowledge_graph("6082-T6 强度", top_k=3)

    assert result["status"] == "ok"
    assert result["evidence"] == [
        {"rank": 1, "paper_id": "P001", "title": "示例文献"}
    ]


def test_graph_snapshot_is_json_ready(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import visualization

    class Record(dict):
        def data(self):
            return dict(self)

    class Result(list):
        def single(self):
            return self[0]

    class Session:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return None

        def run(self, query, **params):
            if "count(r)" in query:
                return Result([Record(count=1)])
            assert "id(source)" in query
            assert "id(target)" in query
            assert "elementId" not in query
            assert params == {"limit": 500}
            return Result([Record(
                source_id="literature-1", source_kind="Literature",
                source_label="示例文献", source_paper_id="P001",
                target_id="knowledge-1", target_kind="Knowledge",
                target_label="抗拉强度为 310 MPa", target_paper_id="P001",
                relationship_type="REPORTS",
            )])

    class Driver:
        def verify_connectivity(self):
            return None

        def session(self, **kwargs):
            assert kwargs == {"database": "neo4j"}
            return Session()

    monkeypatch.setattr(
        visualization,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True, neo4j_database="neo4j"),
    )
    monkeypatch.setattr(visualization, "get_driver", lambda: Driver())

    result = visualization.graph_snapshot()

    assert len(result["nodes"]) == 2
    assert result["links"] == [{
        "id": "link-0", "source": "literature-1", "target": "knowledge-1", "type": "REPORTS"
    }]
    assert result["stats"] == {"Knowledge": 1, "Literature": 1}
    assert result["truncated"] is False


def test_graph_endpoint_reports_missing_configuration(monkeypatch):
    from types import SimpleNamespace
    from fastapi.testclient import TestClient
    from app.main import app
    from skills.materials_kg_skill import visualization

    monkeypatch.setattr(
        visualization, "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=False, neo4j_database=None),
    )
    response = TestClient(app).get("/api/knowledge-graph")

    assert response.status_code == 503
    detail = response.json()["detail"]
    assert "未配置" in detail and "NEO4J_PASSWORD" in detail
    assert "已启动" not in detail
