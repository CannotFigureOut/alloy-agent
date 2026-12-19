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


def test_graph_navigation_lists_and_subgraph(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import visualization

    class Record(dict):
        def data(self):
            return dict(self)

    class Result(list):
        pass

    captured = {}

    class Session:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return None

        def run(self, query, **params):
            assert "elementId" not in query
            if "UNWIND l.perspectives" in query:
                return Result([Record(perspective="工艺设计"), Record(perspective="性能评价")])
            if "UNWIND l.directions" in query:
                captured["direction_params"] = params
                return Result([Record(direction="焊接工艺"), Record(direction="热处理")])
            if "RETURN coalesce(l.paper_id" in query:
                captured["paper_params"] = params
                return Result([
                    Record(paper_id="P001", title="6082 铝合金焊接"),
                    Record(paper_id="P002", title="7075 热处理"),
                ])
            assert "CALL {" not in query
            assert "UNION" in query
            captured["subgraph_params"] = params
            return Result([
                Record(
                    source_id="1", source_kind="Literature", source_label="6082 铝合金焊接",
                    source_paper_id="P001", target_id="2", target_kind="Material",
                    target_label="6082 铝合金", target_paper_id="",
                    relationship_type="ABOUT_MATERIAL",
                ),
                Record(
                    source_id="2", source_kind="Material", source_label="6082 铝合金",
                    source_paper_id="", target_id="3", target_kind="Process",
                    target_label="焊接", target_paper_id="",
                    relationship_type="PROCESSED_BY",
                ),
            ])

    class Driver:
        def verify_connectivity(self):
            return None

        def session(self, **kwargs):
            return Session()

    monkeypatch.setattr(
        visualization,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True, neo4j_database="neo4j"),
    )
    monkeypatch.setattr(visualization, "get_driver", lambda: Driver())

    assert visualization.list_perspectives() == ["工艺设计", "性能评价"]
    assert visualization.list_directions("工艺设计") == ["焊接工艺", "热处理"]
    assert captured["direction_params"] == {"perspective": "工艺设计"}
    papers = visualization.list_papers("焊接工艺")
    assert [paper["paper_id"] for paper in papers] == ["P001", "P002"]
    assert captured["paper_params"] == {"direction": "焊接工艺"}

    result = visualization.subgraph_snapshot(["P001", "P001", " P002 "], limit=10)
    assert captured["subgraph_params"] == {"paper_ids": ["P001", "P002"], "limit": 11}
    assert result["paper_ids"] == ["P001", "P002"]
    assert {node["id"] for node in result["nodes"]} == {"1", "2", "3"}
    assert result["stats"] == {"Literature": 1, "Material": 1, "Process": 1}
    assert result["links"][0] == {
        "id": "link-0", "source": "1", "target": "2", "type": "ABOUT_MATERIAL"
    }
    assert result["truncated"] is False


def test_graph_navigation_validates_inputs():
    from skills.materials_kg_skill import visualization

    with pytest.raises(ValueError):
        visualization.list_directions("  ")
    with pytest.raises(ValueError):
        visualization.list_papers("")
    with pytest.raises(ValueError):
        visualization.subgraph_snapshot([])
    with pytest.raises(ValueError):
        visualization.subgraph_snapshot(["P001"], limit=0)
