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

    def missing_dependency(*args, **kwargs):
        raise RuntimeError("缺少依赖 neo4j")

    monkeypatch.setattr(
        integration,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True),
    )
    monkeypatch.setattr(integration, "rag_query", missing_dependency)

    result = integration.query_knowledge_graph("6082-T6 强度")

    assert result["status"] == "error"
    assert result["error"]["code"] == "MissingDependency"
    assert "neo4j" not in result["error"]["message"].lower()


def test_adapter_returns_schema_ready_evidence(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import integration

    monkeypatch.setattr(
        integration,
        "get_settings",
        lambda refresh=False: SimpleNamespace(neo4j_configured=True),
    )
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
            assert query.timeout == 10
            query = query.text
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
            assert query.timeout == 10
            query = query.text
            assert "elementId" not in query
            if "UNWIND l.perspectives" in query:
                return Result([Record(perspective="工艺设计"), Record(perspective="性能评价")])
            if "UNWIND l.directions" in query:
                captured["direction_params"] = params
                return Result([Record(direction="焊接工艺"), Record(direction="热处理")])
            if "RETURN id(l) AS node_id" in query:
                captured["paper_params"] = params
                return Result([
                    Record(node_id=1, paper_id="P001", title="6082 铝合金焊接"),
                    Record(node_id=4, paper_id="P002", title="7075 热处理"),
                ])
            if "UNWIND $root_ids" in query:
                assert "collect(id(k))[..$statement_probe]" in query
                captured["subgraph_params"] = params
                return Result([
                    Record(root_id=1, statement_ids=[2]),
                    Record(root_id=4, statement_ids=[]),
                ])
            assert "UNWIND $statement_ids" in query
            assert params == {"statement_ids": [2], "entity_probe": 4}
            return Result([
                Record(id=2, kind="Knowledge", label="知识陈述", paper_id="P001", entities=[
                    dict(id=3, kind="Material", label="6082 铝合金", paper_id="", relation="ABOUT_MATERIAL"),
                ]),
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
    papers = visualization.list_papers("焊接工艺", "工艺设计")
    assert [paper["paper_id"] for paper in papers] == ["P001", "P002"]
    assert captured["paper_params"] == {"direction": "焊接工艺", "perspective": "工艺设计", "paper_ids": []}

    result = visualization.subgraph_snapshot(["P001", "P001", " P002 "], limit=10, perspective="工艺设计")
    assert captured["paper_params"]["paper_ids"] == ["P001", "P002"]
    assert captured["paper_params"]["perspective"] == "工艺设计"
    assert captured["subgraph_params"]["root_ids"] == [1, 4]
    assert captured["subgraph_params"]["statement_probe"] == 2
    assert result["paper_ids"] == ["P001", "P002"]
    assert {node["id"] for node in result["nodes"]} == {"1", "2", "3", "4"}
    assert result["stats"] == {"Literature": 2, "Knowledge": 1, "Material": 1}
    assert result["links"][0] == {
        "id": "link-0", "source": "1", "target": "2", "type": "REPORTS"
    }
    assert result["truncated"] is False

    all_papers = visualization.subgraph_snapshot([], limit=10)
    assert captured["paper_params"] == {"direction": None, "perspective": None, "paper_ids": []}
    assert all_papers["paper_ids"] == ["P001", "P002"]


def test_graph_navigation_validates_inputs():
    from skills.materials_kg_skill import visualization

    with pytest.raises(ValueError):
        visualization.list_directions("  ")
    with pytest.raises(ValueError):
        visualization.list_papers("")
    with pytest.raises(ValueError):
        visualization.subgraph_snapshot(["P001"], limit=0)


def test_retrieval_restricts_explicit_grades_without_treating_units_as_alloys():
    from skills.materials_kg_skill import rag_query

    question = "6082 铝合金人工时效对屈服强度有什么影响？"
    grades = rag_query._alloy_grades(question)
    assert grades == ["6082"]
    query = rag_query._lucene_query(rag_query.extract_keywords(question), grades)
    assert query.startswith('+("6082" OR "AA6082")')
    assert '"屈服强度"^' in query and '"时效"^' in query
    assert rag_query._alloy_grades("AA6061-T6 与 6082-T6 的区别") == ["6061", "6082"]
    assert rag_query._alloy_grades("比较 6061 和 6082 铝合金") == ["6061", "6082"]
    assert not rag_query._alloy_grades("2024 年的文献中，1000 h 后能否达到 1200 MPa？")
    assert rag_query._lucene_query(["时效", "硬度"], []) == '"时效" OR "硬度"'


def test_retrieval_limits_expansion_and_preserves_evidence_on_model_timeout(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import rag_query

    calls = []

    def rows(cypher, parameters):
        calls.append((cypher, parameters))
        if "fulltext.queryNodes" in cypher:
            return []
        return [{"statement": "6082-T6 试样强度", "title": "测试文献", "paper_id": "P001"}]

    def model_timeout():
        raise TimeoutError

    monkeypatch.setattr(rag_query, "get_settings", lambda: SimpleNamespace(top_k=5))
    monkeypatch.setattr(rag_query, "_run_rows", rows)
    monkeypatch.setattr(rag_query, "get_llm_client", model_timeout)
    result = rag_query.rag_query("6082-T6 强度", top_k=3, include_context=True)

    assert result["method"] == "contains"
    assert result["retrieved"] == 1
    assert "[来源 1]" in result["answer"]
    assert result["sources"][0]["paper_id"] == "P001"
    assert result["warnings"]
    assert calls[0][1]["pool"] == 12
    assert calls[1][1]["grades"] == ["6082"]
    assert "LIMIT $top_k" in calls[0][0]
    assert "ABOUT_MATERIAL" not in calls[0][0]
    assert "ABOUT_MATERIAL" not in calls[1][0]


def test_retrieval_does_not_retry_database_timeout_as_full_scan(monkeypatch):
    from types import SimpleNamespace
    from skills.materials_kg_skill import integration, rag_query

    calls = []

    def timeout(cypher, parameters):
        calls.append(cypher)
        raise TimeoutError

    settings = SimpleNamespace(top_k=5, neo4j_configured=True)
    monkeypatch.setattr(rag_query, "get_settings", lambda: settings)
    monkeypatch.setattr(rag_query, "_run_rows", timeout)
    monkeypatch.setattr(integration, "get_settings", lambda refresh=False: settings)

    result = integration.query_knowledge_graph("6082-T6 强度")
    assert result["error"]["code"] == "QueryTimeout"
    assert len(calls) == 1


def test_graph_qa_recovers_when_fulltext_procedure_cannot_find_index(monkeypatch):
    from types import SimpleNamespace
    from neo4j.exceptions import Neo4jError
    from skills.materials_kg_skill import rag_query

    class IndexUnavailable(Neo4jError):
        code = "Neo.DatabaseError.Procedure.ProcedureCallFailed"

    calls = []

    def rows(cypher, parameters):
        calls.append(cypher)
        if "fulltext.queryNodes" in cypher:
            assert '"6082-T6"' in parameters["fq"]
            raise IndexUnavailable("There is no such fulltext schema index: knowledge_text")
        assert "6082-t6" in parameters["keywords"]
        return [{"statement": "6082-T6 示例试样", "paper_id": "P001", "title": "示例"}]

    monkeypatch.setattr(rag_query, "get_settings", lambda: SimpleNamespace(top_k=5))
    monkeypatch.setattr(rag_query, "_run_rows", rows)
    result = rag_query.retrieve_context("6082-T6的抗拉强度是多少？")
    assert len(calls) == 2
    assert result["method"] == "contains"
    assert result["snippets"][0]["paper_id"] == "P001"


def test_graph_qa_keeps_sources_when_optional_relationship_query_fails(monkeypatch):
    from types import SimpleNamespace
    from neo4j.exceptions import Neo4jError
    from skills.materials_kg_skill import rag_query

    class SyntaxErrorFromNeo4j(Neo4jError):
        code = "Neo.ClientError.Statement.SyntaxError"

    calls = []

    def rows(cypher, parameters):
        calls.append(cypher)
        if cypher == rag_query.KEYWORD_CYPHER:
            assert parameters["anchor"] == "6082-t6"
            return [{"knowledge_id": 8, "statement": "6082-T6 示例试样", "paper_id": "P001"}]
        raise SyntaxErrorFromNeo4j("Test query rejected")

    monkeypatch.setattr(rag_query, "get_settings", lambda: SimpleNamespace(top_k=5))
    monkeypatch.setattr(rag_query, "_run_rows", rows)
    result = rag_query.retrieve_context("6082-T6的抗拉强度是多少？")
    assert calls == [rag_query.FULLTEXT_CYPHER, rag_query.KEYWORD_CYPHER, rag_query.ENTITIES_CYPHER]
    assert result["method"] == "contains"
    assert result["snippets"][0]["paper_id"] == "P001"
