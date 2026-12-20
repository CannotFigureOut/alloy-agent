"""Host-side web adapters for the bundled knowledge-graph and literature Skills.

The Skill packages remain the source of truth.  This module only validates web
requests, calls their public Python APIs, and exposes safe local files to the UI.
"""
from __future__ import annotations

import base64
import binascii
import asyncio
import importlib
import importlib.util
import logging
import os
import re
from pathlib import Path
from typing import Literal
from urllib.parse import quote

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator

from .config import ROOT, sync_skill_model_settings as _sync_skill_model_settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/workbench", tags=["skill-workbench"])
UPLOAD_DIR = ROOT / "data" / "workbench_uploads"
LITERATURE_ROOT = ROOT / "skills" / "alloy-literature-search" / "runtime"
MAX_UPLOAD_BYTES = 80 * 1024 * 1024
PAPER_ID_RE = re.compile(r"^[\w.-]{1,160}$", re.UNICODE)


class LiteratureSearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)
    top_k: int = Field(5, ge=1, le=20)
    language: Literal["zh", "en"] | None = None
    paper_id: str | None = Field(None, max_length=160)
    mode: Literal["rerank", "dense"] = "rerank"

    @field_validator("query", "paper_id")
    @classmethod
    def strip_text(cls, value):
        return value.strip() if isinstance(value, str) else value


class GraphQueryRequest(BaseModel):
    question: str = Field(min_length=1, max_length=6000)
    top_k: int = Field(5, ge=1, le=15)

    @field_validator("question")
    @classmethod
    def strip_question(cls, value):
        return value.strip()


class DocumentUploadRequest(BaseModel):
    file_name: str = Field(min_length=1, max_length=255)
    content_base64: str = Field(min_length=1, max_length=120_000_000)
    paper_id: str | None = Field(None, max_length=160)
    language: Literal["auto", "zh", "en"] = "auto"
    backend: Literal["auto", "pdf2md_skill", "pymupdf4llm", "pymupdf_enhanced"] = "auto"
    table_strategy: Literal["lines", "lines_strict", "text", "explicit"] = "lines_strict"
    write_images: bool = True
    dpi: int = Field(150, ge=72, le=600)
    prefer_external_skill: bool = True


class PaperSaveRequest(BaseModel):
    paper_id: str = Field(min_length=1, max_length=160)
    markdown: str = Field(max_length=20_000_000)


class GraphBuildRequest(PaperSaveRequest):
    title: str | None = Field(None, max_length=500)
    backend: Literal["native", "graphrag"] = "native"


class SyncRequest(BaseModel):
    limit: int | None = Field(None, ge=0, le=10000)
    force: bool = False
    dry_run: bool = False


class GraphSubgraphRequest(BaseModel):
    perspective: str | None = Field(None, max_length=200)
    direction: str | None = Field(None, max_length=200)
    paper_ids: list[str] = Field(default_factory=list)
    limit: int = Field(500, ge=1, le=1000)

    @field_validator("perspective", "direction")
    @classmethod
    def clean_scope(cls, value):
        return (value or "").strip() or None

    @field_validator("paper_ids")
    @classmethod
    def clean_paper_ids(cls, value):
        cleaned = list(dict.fromkeys(item.strip() for item in value if item.strip()))
        if value and not cleaned:
            raise ValueError("文献 ID 不能为空")
        return cleaned


def _safe_paper_id(value: str) -> str:
    value = value.strip()
    if not PAPER_ID_RE.fullmatch(value) or value in {".", ".."}:
        raise HTTPException(422, "paper_id 只能包含文字、数字、点、下划线和连字符")
    return value


def _skill_error(exc: Exception, fallback: str = "Skill 执行失败") -> HTTPException:
    if isinstance(exc, FileNotFoundError):
        status = 404
    elif isinstance(exc, ValueError):
        status = 422
    elif isinstance(
        exc,
        (ImportError, ModuleNotFoundError, RuntimeError, TimeoutError, ConnectionError, OSError),
    ):
        status = 503
    else:
        status = 500
    text = str(exc).strip() or fallback
    if isinstance(exc, AttributeError) and "NoneType" in text and "choices" in text:
        status = 503
        text = (
            "模型接口未返回有效响应；请稍后重试，或在模型设置中检查 "
            "Base URL、模型名和 API Key。"
        )
    return HTTPException(status, text[:4000])



def _paper_payload(paper: dict) -> dict:
    pid = paper["paper_id"]
    from skills.materials_kg_skill.pdf_parser import list_paper_images

    images = [
        {
            "name": Path(path).name,
            "url": f"/api/workbench/papers/{quote(pid, safe='')}/images/{quote(Path(path).name, safe='')}",
        }
        for path in list_paper_images(pid)
    ]
    return {
        **paper,
        "markdown_url": f"/api/workbench/papers/{quote(pid, safe='')}/download",
        "images": images,
    }


def _paper_path(paper_id: str) -> Path:
    from skills.materials_kg_skill.config import get_settings

    root = get_settings(refresh=True).paper_library_dir.expanduser().resolve()
    path = (root / f"{paper_id}.md").resolve()
    if path.parent != root:
        raise HTTPException(400, "论文路径无效")
    return path


def _source_for_paper(paper_id: str) -> Path | None:
    for root in (UPLOAD_DIR, LITERATURE_ROOT / "sources"):
        for suffix in (".pdf", ".md", ".markdown", ".txt"):
            path = root / f"{paper_id}{suffix}"
            if path.is_file():
                return path.resolve()
    return None


def _is_lfs_pointer(path: Path) -> bool:
    """Return True when a supposed binary is only a Git LFS pointer file."""
    try:
        if not path.is_file() or path.stat().st_size > 1024:
            return False
        return path.read_bytes().startswith(b"version https://git-lfs.github.com/spec/v1")
    except OSError:
        return False


def _mark_pdf_availability(result: dict) -> dict:
    for item in result.get("evidence", []) if isinstance(result, dict) else []:
        source = item.get("source") if isinstance(item, dict) else None
        relative = source.get("original_pdf_path") if isinstance(source, dict) else None
        if not relative:
            continue
        candidate = (LITERATURE_ROOT / relative).resolve()
        root = LITERATURE_ROOT.resolve()
        source["pdf_available"] = (
            candidate.is_relative_to(root)
            and candidate.is_file()
            and not _is_lfs_pointer(candidate)
        )
    return result


@router.get("/status")
def workbench_status():
    try:
        settings = _sync_skill_model_settings()
        from skills.materials_kg_skill.pdf_parser import list_paper_library

        neo4j = {"configured": settings.neo4j_configured, "connected": False, "error": None}
        graph = {"stats": None, "stats_error": None}
        if settings.neo4j_configured:
            try:
                from skills.materials_kg_skill.config import get_driver

                get_driver().verify_connectivity()
                neo4j["connected"] = True
                try:
                    from skills.materials_kg_skill.rag_query import graph_stats

                    graph["stats"] = graph_stats()
                except Exception as exc:  # status should remain available if stats fail
                    graph["stats_error"] = str(exc)[:500]
            except Exception as exc:  # local diagnostic only
                neo4j["error"] = str(exc)[:500]
        graphrag_installed = importlib.util.find_spec("neo4j_graphrag") is not None
        embedding_base_url = getattr(settings, "embedding_base_url", None)
        llm_base_url = getattr(settings, "llm_base_url", None)
        embedding_endpoint_likely_supported = bool(
            embedding_base_url
            or not llm_base_url
            or "deepseek" not in llm_base_url.lower()
        )
        return {
            "knowledge_graph": {
                "neo4j": neo4j,
                "graph": graph,
                "llm_configured": settings.llm_configured,
                "pdf2md_available": settings.pdf2md_available,
                "capabilities": {
                    "native_graph_build": {
                        "available": bool(neo4j["connected"] and settings.llm_configured),
                    },
                    "native_pdf": {
                        "pymupdf": importlib.util.find_spec("fitz") is not None,
                        "pymupdf4llm": importlib.util.find_spec("pymupdf4llm") is not None,
                    },
                    "pdf2md_skill": {
                        "available": settings.pdf2md_available,
                        "requires": "PDF2MD_SKILL_DIR；扫描件 OCR 还需该 Skill 要求的 Ark API Key",
                    },
                    "graphrag": {
                        "package_installed": graphrag_installed,
                        "ready_for_attempt": bool(
                            graphrag_installed
                            and neo4j["connected"]
                            and settings.llm_configured
                            and embedding_endpoint_likely_supported
                        ),
                        "embedding_model": getattr(settings, "embedding_model", None),
                        "embedding_base_url_configured": bool(embedding_base_url),
                        "embedding_endpoint_likely_supported": embedding_endpoint_likely_supported,
                        "requires": "支持 OpenAI Embeddings 接口的服务；当前 DeepSeek 对话模型配置不能自动满足该要求",
                    },
                },
                "config": settings.public_dict(),
                "paper_count": len(list_paper_library()),
            },
            "literature": _literature_stats(),
        }
    except Exception as exc:
        raise _skill_error(exc, "无法读取工作台状态") from None


@router.post("/literature/search")
def literature_search(body: LiteratureSearchRequest):
    try:
        if body.paper_id:
            _safe_paper_id(body.paper_id)
        module = importlib.import_module(
            "skills.alloy-literature-search.alloy_literature_search"
        )

        result = module.search_alloy_literature(
            body.query,
            top_k=body.top_k,
            language=body.language,
            paper_id=body.paper_id,
            mode=body.mode,
        )
        return _mark_pdf_availability(result)
    except Exception as exc:
        raise _skill_error(exc, "智能检索失败") from None


def _literature_stats() -> dict:
    source_dir = LITERATURE_ROOT / "sources"
    markdown = list(source_dir.glob("*.md")) if source_dir.is_dir() else []
    pdfs = list(source_dir.glob("*.pdf")) if source_dir.is_dir() else []
    markdown_lfs_missing = sum(_is_lfs_pointer(path) for path in markdown)
    pdf_lfs_missing = sum(_is_lfs_pointer(path) for path in pdfs)
    database = LITERATURE_ROOT / "data" / "alloy_literature.sqlite"
    database_lfs_missing = _is_lfs_pointer(database)
    database_ready = database.is_file() and not database_lfs_missing
    try:
        module = importlib.import_module(
            "skills.alloy-literature-search.alloy_literature_search"
        )
        runtime_issues = module.runtime_issues(LITERATURE_ROOT)
    except Exception as exc:  # status endpoint should still render the rest
        runtime_issues = [f"无法检查运行资源：{exc}"]
    return {
        "markdown_count": len(markdown),
        "markdown_lfs_missing": markdown_lfs_missing,
        "pdf_count": len(pdfs) - pdf_lfs_missing,
        "pdf_total_count": len(pdfs),
        "pdf_lfs_missing": pdf_lfs_missing,
        "database_ready": database_ready,
        "database_lfs_missing": database_lfs_missing,
        "database_size_mb": round(database.stat().st_size / 1024 / 1024, 1)
        if database_ready
        else 0,
        "runtime_ready": not runtime_issues,
        "runtime_issues": runtime_issues,
        "catalog_url": "/api/workbench/literature/catalog",
    }


@router.get("/literature/stats")
def literature_stats():
    return _literature_stats()


@router.get("/literature/catalog")
def literature_catalog():
    path = LITERATURE_ROOT / "文献目录.html"
    if not path.is_file():
        raise HTTPException(404, "文献目录不存在")
    return FileResponse(path, media_type="text/html; charset=utf-8")


@router.get("/literature/source/{paper_id}/{kind}")
def literature_source(paper_id: str, kind: Literal["markdown", "pdf"]):
    pid = _safe_paper_id(paper_id)
    suffix = ".md" if kind == "markdown" else ".pdf"
    path = (LITERATURE_ROOT / "sources" / f"{pid}{suffix}").resolve()
    if path.parent != (LITERATURE_ROOT / "sources").resolve() or not path.is_file():
        raise HTTPException(404, f"未找到 {pid} 的{kind}文件")
    if _is_lfs_pointer(path):
        label = "原 PDF" if kind == "pdf" else "Markdown 原文"
        raise HTTPException(
            503,
            f"{label}尚未由 Git LFS 下载；网络恢复后请在仓库运行 git lfs pull。",
        )
    media = "text/markdown; charset=utf-8" if kind == "markdown" else "application/pdf"
    return FileResponse(path, media_type=media, filename=path.name if kind == "markdown" else None)


@router.post("/knowledge-graph/query")
async def knowledge_graph_query(body: GraphQueryRequest):
    return await _query_graph(body, evidence_only=False)


@router.post("/knowledge-graph/evidence")
async def knowledge_graph_evidence(body: GraphQueryRequest):
    """Return the graph's evidence without passing it to a language model."""
    return await _query_graph(body, evidence_only=True)


async def _query_graph(body: GraphQueryRequest, *, evidence_only: bool):
    try:
        if not evidence_only:
            _sync_skill_model_settings()
        from skills.materials_kg_skill.rag_query import rag_query

        options = {"evidence_only": True} if evidence_only else {}
        return await asyncio.wait_for(
            asyncio.to_thread(rag_query, body.question, top_k=body.top_k, include_context=True, **options),
            timeout=55,
        )
    except Exception as exc:
        from skills.materials_kg_skill.integration import _runtime_error

        error = _runtime_error(body.question, exc)["error"]
        status = {"QueryTimeout": 504, "GraphQueryFailed": 500}.get(error["code"], 503)
        raise HTTPException(status, error["message"]) from None


@router.get("/knowledge-graph/navigation/perspectives")
def knowledge_graph_perspectives():
    try:
        from skills.materials_kg_skill.visualization import list_perspectives

        return {"perspectives": list_perspectives()}
    except Exception as exc:
        raise _skill_error(exc, "读取知识图谱视角失败") from None


@router.get("/knowledge-graph/navigation/directions")
def knowledge_graph_directions(perspective: str = Query(min_length=1, max_length=200)):
    perspective = perspective.strip()
    try:
        from skills.materials_kg_skill.visualization import list_directions

        return {
            "perspective": perspective,
            "directions": list_directions(perspective),
        }
    except Exception as exc:
        raise _skill_error(exc, "读取研究方向失败") from None


@router.get("/knowledge-graph/navigation/papers")
def knowledge_graph_papers(
    direction: str = Query(min_length=1, max_length=200),
    perspective: str | None = Query(None, max_length=200),
):
    direction = direction.strip()
    try:
        from skills.materials_kg_skill.visualization import list_papers

        papers = list_papers(direction, perspective)
        return {"direction": direction, "count": len(papers), "papers": papers}
    except Exception as exc:
        raise _skill_error(exc, "读取方向文献失败") from None


@router.post("/knowledge-graph/navigation/subgraph")
def knowledge_graph_subgraph(body: GraphSubgraphRequest):
    try:
        from skills.materials_kg_skill.visualization import subgraph_snapshot

        return subgraph_snapshot(body.paper_ids, body.limit, perspective=body.perspective,
                                 direction=body.direction)
    except ValueError as exc:
        raise _skill_error(exc, "绘制聚合知识图谱失败") from None
    except Exception as exc:
        from neo4j.exceptions import AuthError, Neo4jError, ServiceUnavailable, SessionExpired
        from skills.materials_kg_skill.visualization import Neo4jNotConfigured

        code = str(getattr(exc, "code", "") or "")
        logger.warning("Graph generation failed: %s %s", type(exc).__name__, code)
        if "timedout" in code.lower() or isinstance(exc, TimeoutError):
            raise HTTPException(504, "生成图谱超时，请稍后重试或缩小文献范围。") from None
        if isinstance(exc, Neo4jNotConfigured):
            raise HTTPException(503, "Neo4j 尚未配置，请检查服务端连接设置。") from None
        if isinstance(exc, AuthError):
            raise HTTPException(503, "Neo4j 身份验证失败，请检查服务端凭据。") from None
        if isinstance(exc, (ServiceUnavailable, SessionExpired, OSError)):
            raise HTTPException(503, "无法连接 Neo4j，请确认服务已启动。") from None
        if isinstance(exc, Neo4jError):
            raise HTTPException(500, "Neo4j 已连接，但图谱查询执行失败，请查看服务日志中的错误代码。") from None
        logger.exception("Unexpected graph generation failure")
        raise HTTPException(500, "图谱生成失败，请查看服务日志。") from None


@router.post("/knowledge-graph/indexes")
def knowledge_graph_indexes():
    try:
        from skills.materials_kg_skill.kg_builder import ensure_indexes

        statements = ensure_indexes()
        return {"ok": True, "statements": statements, "count": len(statements)}
    except Exception as exc:
        raise _skill_error(exc, "创建图谱索引失败") from None


@router.get("/papers")
def papers():
    try:
        from skills.materials_kg_skill.pdf_parser import list_paper_library

        return {"papers": [_paper_payload(item) for item in list_paper_library()]}
    except Exception as exc:
        raise _skill_error(exc, "读取论文库失败") from None


@router.get("/papers/{paper_id}")
def paper_detail(paper_id: str):
    pid = _safe_paper_id(paper_id)
    try:
        from skills.materials_kg_skill.pdf_parser import list_paper_library, load_paper

        item = next((p for p in list_paper_library() if p["paper_id"] == pid), None)
        if item is None:
            raise FileNotFoundError(f"论文库中不存在：{pid}")
        return {"paper": _paper_payload(item), "markdown": load_paper(pid)}
    except Exception as exc:
        raise _skill_error(exc, "读取论文失败") from None


@router.post("/papers/save")
def paper_save(body: PaperSaveRequest):
    pid = _safe_paper_id(body.paper_id)
    if not body.markdown.strip():
        raise HTTPException(422, "Markdown 内容不能为空")
    try:
        from skills.materials_kg_skill.pdf_parser import save_paper

        path = save_paper(pid, body.markdown)
        return {"ok": True, "paper_id": pid, "path": path, "characters": len(body.markdown)}
    except Exception as exc:
        raise _skill_error(exc, "保存 Markdown 失败") from None


@router.get("/papers/{paper_id}/download")
def paper_download(paper_id: str):
    pid = _safe_paper_id(paper_id)
    path = _paper_path(pid)
    if not path.is_file():
        raise HTTPException(404, "论文 Markdown 不存在")
    return FileResponse(path, media_type="text/markdown; charset=utf-8", filename=path.name)


@router.get("/papers/{paper_id}/images/{image_name}")
def paper_image(paper_id: str, image_name: str):
    pid = _safe_paper_id(paper_id)
    if Path(image_name).name != image_name:
        raise HTTPException(400, "图片名称无效")
    from skills.materials_kg_skill.config import get_settings
    from skills.materials_kg_skill.pdf_parser import assets_dir_for

    folder = assets_dir_for(get_settings(refresh=True).paper_library_dir.expanduser().resolve(), pid).resolve()
    path = (folder / image_name).resolve()
    if path.parent != folder or not path.is_file():
        raise HTTPException(404, "图片不存在")
    return FileResponse(path)


@router.post("/papers/parse")
def paper_parse(body: DocumentUploadRequest):
    suffix = Path(body.file_name).suffix.lower()
    if suffix not in {".pdf", ".md", ".markdown", ".txt"}:
        raise HTTPException(422, "仅支持 PDF、Markdown 和 TXT 文件")
    try:
        raw = body.content_base64.split(",", 1)[-1]
        content = base64.b64decode(raw, validate=True)
    except (binascii.Error, ValueError):
        raise HTTPException(422, "上传内容不是有效的 Base64") from None
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "文件不能超过 80 MB")
    if not content:
        raise HTTPException(422, "上传文件为空")

    try:
        from skills.materials_kg_skill.pdf_parser import (
            list_paper_images,
            parse_pdf_to_markdown,
            sanitize_paper_id,
        )

        if body.backend == "pdf2md_skill":
            from skills.materials_kg_skill.config import get_settings

            settings = get_settings(refresh=True)
            if not body.prefer_external_skill:
                raise HTTPException(422, "选择 pdf2md Skill 后必须勾选‘优先使用外部 pdf2md Skill’")
            if not settings.pdf2md_available:
                raise HTTPException(
                    503,
                    "pdf2md Skill 尚未配置：请设置 PDF2MD_SKILL_DIR 指向 pdf2md-agent-skill 仓库；扫描件 OCR 还需配置该 Skill 使用的 Ark API Key。",
                )

        pid = _safe_paper_id(body.paper_id) if body.paper_id else sanitize_paper_id(Path(body.file_name).stem)
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
        source = (UPLOAD_DIR / f"{pid}{suffix}").resolve()
        if source.parent != UPLOAD_DIR.resolve():
            raise HTTPException(400, "上传路径无效")
        source.write_bytes(content)
        markdown = parse_pdf_to_markdown(
            source,
            language=body.language,
            paper_id=pid,
            prefer_external_skill=body.prefer_external_skill,
            save_to_library=True,
            backend=body.backend,
            write_images=body.write_images,
            table_strategy=body.table_strategy,
            dpi=body.dpi,
        )
        return {
            "paper_id": pid,
            "source_name": body.file_name,
            "source_path": str(source),
            "characters": len(markdown),
            "markdown": markdown,
            "images": [
                {
                    "name": Path(path).name,
                    "url": f"/api/workbench/papers/{quote(pid, safe='')}/images/{quote(Path(path).name, safe='')}",
                }
                for path in list_paper_images(pid)
            ],
        }
    except HTTPException:
        raise
    except Exception as exc:
        raise _skill_error(exc, "文献解析失败") from None


@router.post("/knowledge-graph/build")
def knowledge_graph_build(body: GraphBuildRequest):
    pid = _safe_paper_id(body.paper_id)
    if not body.markdown.strip():
        raise HTTPException(422, "Markdown 内容不能为空")
    try:
        _sync_skill_model_settings()
        from skills.materials_kg_skill.pdf_parser import save_paper
        from skills.materials_kg_skill.kg_builder import build_from_pdf_graphrag, build_knowledge_graph

        saved = Path(save_paper(pid, body.markdown)).resolve()
        source = _source_for_paper(pid) or saved
        if body.backend == "graphrag":
            if source.suffix.lower() != ".pdf":
                raise FileNotFoundError("GraphRAG 后端需要先上传同一 paper_id 的 PDF")
            result = build_from_pdf_graphrag(str(source), pid, body.title or pid)
        else:
            result = build_knowledge_graph(
                body.markdown,
                pid,
                body.title or pid,
                source_file=str(source),
            )
        return {"ok": True, "backend": body.backend, "result": result}
    except Exception as exc:
        raise _skill_error(exc, "构建知识图谱失败") from None


@router.post("/knowledge-graph/sync")
def knowledge_graph_sync(body: SyncRequest):
    try:
        _sync_skill_model_settings()
        from skills.materials_kg_skill.library_sync import sync_library

        return sync_library(limit=body.limit, force=body.force, dry_run=body.dry_run)
    except Exception as exc:
        raise _skill_error(exc, "语义文献库同步失败") from None
