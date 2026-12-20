import base64
import importlib
from types import SimpleNamespace

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def _temp_library(monkeypatch, tmp_path):
    monkeypatch.setenv("PAPER_LIBRARY_DIR", str(tmp_path / "papers"))
    from skills.materials_kg_skill import config as kg_config

    monkeypatch.setattr(kg_config, "_settings", None)
    monkeypatch.setattr(kg_config, "_llm_client", None)
    return tmp_path / "papers"


def test_literature_stats_exposes_bundled_library():
    from app import workbench

    response = client.get("/api/workbench/literature/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["markdown_count"] >= 154
    assert data["pdf_total_count"] > 0
    # A fully populated checkout has no unresolved Git LFS pointers.
    pdfs = list((workbench.LITERATURE_ROOT / "sources").glob("*.pdf"))
    assert data["pdf_total_count"] == len(pdfs)
    assert data["pdf_lfs_missing"] == sum(workbench._is_lfs_pointer(p) for p in pdfs)
    assert data["pdf_count"] + data["pdf_lfs_missing"] == data["pdf_total_count"]
    database = workbench.LITERATURE_ROOT / "data" / "alloy_literature.sqlite"
    database_lfs_missing = workbench._is_lfs_pointer(database)
    assert data["database_ready"] is (database.is_file() and not database_lfs_missing)
    assert data["database_lfs_missing"] is database_lfs_missing
    assert data["runtime_ready"] is (not data["runtime_issues"])
    assert data["catalog_url"] == "/api/workbench/literature/catalog"


def test_literature_search_calls_skill_public_function(monkeypatch):
    module = importlib.import_module(
        "skills.alloy-literature-search.alloy_literature_search"
    )
    seen = {}

    def fake_search(query, **kwargs):
        seen.update(query=query, **kwargs)
        return {
            "status": "ok",
            "data": {"result_count": 1},
            "evidence": [{"paper_id": "P001", "text": "evidence"}],
            "warnings": [],
        }

    monkeypatch.setattr(module, "search_alloy_literature", fake_search)
    response = client.post(
        "/api/workbench/literature/search",
        json={
            "query": "  6082 时效  ",
            "top_k": 3,
            "language": "zh",
            "paper_id": "P001",
            "mode": "dense",
        },
    )
    assert response.status_code == 200
    assert response.json()["evidence"][0]["paper_id"] == "P001"
    assert seen == {
        "query": "6082 时效",
        "top_k": 3,
        "language": "zh",
        "paper_id": "P001",
        "mode": "dense",
    }



def test_lfs_pointer_pdf_is_reported_unavailable(monkeypatch, tmp_path):
    from app import workbench

    root = tmp_path / "runtime"
    source_dir = root / "sources"
    source_dir.mkdir(parents=True)
    (source_dir / "P001.md").write_text("# paper", encoding="utf-8")
    (source_dir / "P001.pdf").write_text(
        "version https://git-lfs.github.com/spec/v1\n"
        "oid sha256:0123456789abcdef\n"
        "size 123456\n",
        encoding="utf-8",
    )
    data_dir = root / "data"
    data_dir.mkdir()
    (data_dir / "alloy_literature.sqlite").write_bytes(b"sqlite")
    monkeypatch.setattr(workbench, "LITERATURE_ROOT", root)

    stats = client.get("/api/workbench/literature/stats")
    assert stats.status_code == 200
    assert stats.json()["pdf_count"] == 0
    assert stats.json()["pdf_total_count"] == 1
    assert stats.json()["pdf_lfs_missing"] == 1

    response = client.get("/api/workbench/literature/source/P001/pdf")
    assert response.status_code == 503
    assert "git lfs pull" in response.json()["detail"]

    (source_dir / "P001.md").write_text(
        "version https://git-lfs.github.com/spec/v1\n"
        "oid sha256:0123456789abcdef\n"
        "size 123456\n",
        encoding="utf-8",
    )
    markdown = client.get("/api/workbench/literature/source/P001/markdown")
    assert markdown.status_code == 503
    assert "git lfs pull" in markdown.json()["detail"]
    assert stats.json()["runtime_ready"] is False
    assert stats.json()["runtime_issues"]


def test_search_marks_lfs_pdf_unavailable(monkeypatch, tmp_path):
    from app import workbench

    root = tmp_path / "runtime"
    source_dir = root / "sources"
    source_dir.mkdir(parents=True)
    (source_dir / "P001.pdf").write_text(
        "version https://git-lfs.github.com/spec/v1\n"
        "oid sha256:0123456789abcdef\n"
        "size 123456\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(workbench, "LITERATURE_ROOT", root)
    result = workbench._mark_pdf_availability(
        {"evidence": [{"source": {"original_pdf_path": "sources/P001.pdf"}}]}
    )
    assert result["evidence"][0]["source"]["pdf_available"] is False


def test_markdown_upload_save_and_read(monkeypatch, tmp_path):
    from app import workbench

    _temp_library(monkeypatch, tmp_path)
    monkeypatch.setattr(workbench, "UPLOAD_DIR", tmp_path / "uploads")
    markdown = "# 测试文献\n\n屈服强度为 300 MPa。"
    encoded = base64.b64encode(markdown.encode("utf-8")).decode("ascii")

    response = client.post(
        "/api/workbench/papers/parse",
        json={
            "file_name": "test.md",
            "content_base64": encoded,
            "paper_id": "WEB_TEST",
        },
    )
    assert response.status_code == 200
    assert response.json()["markdown"] == markdown

    detail = client.get("/api/workbench/papers/WEB_TEST")
    assert detail.status_code == 200
    assert detail.json()["markdown"] == markdown
    assert detail.json()["paper"]["paper_id"] == "WEB_TEST"

    updated = markdown + "\n\n人工校对完成。"
    saved = client.post(
        "/api/workbench/papers/save",
        json={"paper_id": "WEB_TEST", "markdown": updated},
    )
    assert saved.status_code == 200
    assert client.get("/api/workbench/papers/WEB_TEST/download").text.replace("\r\n", "\n") == updated


def test_graph_query_calls_public_skill_api(monkeypatch):
    from app import workbench
    from skills.materials_kg_skill import rag_query as rag_module

    monkeypatch.setattr(workbench, "_sync_skill_model_settings", lambda: None)
    monkeypatch.setattr(
        rag_module,
        "rag_query",
        lambda question, top_k, include_context: {
            "question": question,
            "answer": "图谱回答",
            "sources": [],
            "keywords": ["6082"],
            "retrieved": 0,
            "method": "keyword",
            "context": "",
        },
    )
    response = client.post(
        "/api/workbench/knowledge-graph/query",
        json={"question": "  6082 的强度？ ", "top_k": 4},
    )
    assert response.status_code == 200
    assert response.json()["answer"] == "图谱回答"
    assert response.json()["question"] == "6082 的强度？"


def test_local_graph_evidence_does_not_use_model(monkeypatch):
    from app import workbench
    from skills.materials_kg_skill import rag_query

    def forbidden():
        raise AssertionError("Local evidence must not use the model")

    monkeypatch.setattr(workbench, "_sync_skill_model_settings", forbidden)
    monkeypatch.setattr(rag_query, "get_llm_client", forbidden)
    monkeypatch.setattr(rag_query, "retrieve_context", lambda question, top_k: {
        "snippets": [{"statement": "6082 时效", "title": "示例文献", "paper_id": "P001"}],
        "context": "图谱证据", "method": "fulltext", "keywords": ["6082"],
    })
    result = client.post("/api/workbench/knowledge-graph/evidence", json={"question": "6082 的强度？"})
    assert result.status_code == 200
    data = result.json()
    assert data["sources"][0]["paper_id"] == "P001"
    assert data["context"] == "图谱证据" and "[来源 1]" in data["answer"]
    assert not data["warnings"]


def test_graph_navigation_endpoints_forward_to_skill(monkeypatch):
    from skills.materials_kg_skill import visualization

    monkeypatch.setattr(visualization, "list_perspectives", lambda: ["工艺设计"])
    monkeypatch.setattr(visualization, "list_directions", lambda perspective: [f"{perspective}-方向"])
    monkeypatch.setattr(
        visualization,
        "list_papers",
        lambda direction, perspective=None: [{"paper_id": "P001", "title": "示例文献"}],
    )
    captured = {}

    def fake_subgraph(paper_ids, limit, *, perspective=None, direction=None):
        captured["args"] = (paper_ids, limit, perspective, direction)
        return {
            "nodes": [],
            "links": [],
            "stats": {},
            "shown_relationships": 0,
            "total_relationships": 0,
            "truncated": False,
            "paper_ids": paper_ids,
        }

    monkeypatch.setattr(visualization, "subgraph_snapshot", fake_subgraph)

    assert client.get("/api/workbench/knowledge-graph/navigation/perspectives").json() == {
        "perspectives": ["工艺设计"]
    }
    assert client.get(
        "/api/workbench/knowledge-graph/navigation/directions",
        params={"perspective": " 工艺设计 "},
    ).json() == {"perspective": "工艺设计", "directions": ["工艺设计-方向"]}
    papers = client.get(
        "/api/workbench/knowledge-graph/navigation/papers",
        params={"direction": "焊接工艺"},
    ).json()
    assert papers["count"] == 1
    assert papers["papers"][0]["paper_id"] == "P001"

    response = client.post(
        "/api/workbench/knowledge-graph/navigation/subgraph",
        json={"paper_ids": [" P001 ", "P001", "P002"], "limit": 100, "perspective": "工艺设计", "direction": "焊接工艺"},
    )
    assert response.status_code == 200
    assert captured["args"] == (["P001", "P002"], 100, "工艺设计", "焊接工艺")

    unfiltered = client.post("/api/workbench/knowledge-graph/navigation/subgraph", json={})
    assert unfiltered.status_code == 200
    assert captured["args"] == ([], 500, None, None)

    invalid = client.post(
        "/api/workbench/knowledge-graph/navigation/subgraph",
        json={"paper_ids": ["  "], "limit": 100},
    )
    assert invalid.status_code == 422


def test_graph_navigation_reports_missing_neo4j(monkeypatch):
    from skills.materials_kg_skill import visualization

    def missing():
        raise visualization.Neo4jNotConfigured("Neo4j 尚未配置：缺少 NEO4J_PASSWORD")

    monkeypatch.setattr(visualization, "list_perspectives", missing)
    response = client.get("/api/workbench/knowledge-graph/navigation/perspectives")
    assert response.status_code == 503
    assert "NEO4J_PASSWORD" in response.json()["detail"]


def test_status_is_redacted(monkeypatch):
    from app import workbench
    from skills.materials_kg_skill import pdf_parser

    settings = SimpleNamespace(
        neo4j_configured=False,
        llm_configured=True,
        pdf2md_available=False,
        public_dict=lambda: {
            "NEO4J_PASSWORD": "***",
            "LLM_API_KEY": "***",
            "LLM_MODEL": "deepseek-chat",
        },
    )
    monkeypatch.setattr(workbench, "_sync_skill_model_settings", lambda: settings)
    monkeypatch.setattr(pdf_parser, "list_paper_library", lambda: [])
    response = client.get("/api/workbench/status")
    assert response.status_code == 200
    text = response.text
    assert '"LLM_API_KEY":"***"' in text
    assert "actual-secret" not in text


def test_rejects_unsafe_ids_and_graphrag_without_pdf(monkeypatch, tmp_path):
    from app import workbench

    _temp_library(monkeypatch, tmp_path)
    monkeypatch.setattr(workbench, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(workbench, "_sync_skill_model_settings", lambda: None)

    unsafe = client.post(
        "/api/workbench/papers/save",
        json={"paper_id": "../outside", "markdown": "content"},
    )
    assert unsafe.status_code == 422

    response = client.post(
        "/api/workbench/knowledge-graph/build",
        json={
            "paper_id": "NO_PDF",
            "markdown": "# only markdown",
            "backend": "graphrag",
        },
    )
    assert response.status_code == 404
    assert "需要先上传" in response.json()["detail"]

def test_graph_generation_distinguishes_query_errors_from_connection_failure(monkeypatch, caplog):
    from neo4j.exceptions import Neo4jError
    from skills.materials_kg_skill import visualization

    class QuerySyntaxError(Neo4jError):
        code = "Neo.ClientError.Statement.SyntaxError"

    def invalid_query(*args, **kwargs):
        raise QuerySyntaxError("private query details")

    monkeypatch.setattr(visualization, "subgraph_snapshot", invalid_query)
    response = client.post("/api/workbench/knowledge-graph/navigation/subgraph", json={})
    assert response.status_code == 500
    assert "图谱查询执行失败" in response.json()["detail"]
    assert "private query details" not in response.text
    assert "Neo.ClientError.Statement.SyntaxError" in caplog.text


def test_graph_qa_reports_query_failure_separately(monkeypatch, caplog):
    from neo4j.exceptions import Neo4jError
    from skills.materials_kg_skill import rag_query

    class QueryError(Neo4jError):
        code = "Neo.ClientError.Statement.TypeError"

    def broken(*args, **kwargs):
        raise QueryError("private graph query details")

    monkeypatch.setattr(rag_query, "rag_query", broken)
    response = client.post("/api/workbench/knowledge-graph/query",
                           json={"question": "6082-T6 的抗拉强度是多少？", "top_k": 5})
    assert response.status_code == 500
    assert "问答查询执行失败" in response.json()["detail"]
    assert "private graph query details" not in response.text
    assert "Neo.ClientError.Statement.TypeError" in caplog.text
