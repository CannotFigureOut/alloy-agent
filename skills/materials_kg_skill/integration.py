"""Thin alloy-agent adapter for the materials knowledge-graph skill.

The adapter stays inside the skill so the host registry, workflow, planner and
front end do not depend on Neo4j or PDF tooling.
"""
from __future__ import annotations

import asyncio
from typing import Any

from .config import get_driver, get_settings
from .rag_query import rag_query

SKILL_ID = "materials-knowledge-graph"


def _error_result(question: str, code: str, message: str) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "status": "error",
        "skill_id": SKILL_ID,
        "data": {"question": question},
        "evidence": [],
        "warnings": [message],
        "error": {"code": code, "message": message},
    }


def _runtime_error(question: str, exc: Exception) -> dict[str, Any]:
    """Map expected deployment failures to stable, non-secret API errors."""
    text = str(exc)
    if isinstance(exc, (ImportError, ModuleNotFoundError)) or "缺少依赖" in text:
        return _error_result(
            question,
            "MissingDependency",
            "知识图谱缺少运行依赖；请安装 requirements-core.txt。",
        )
    if "LLM 尚未配置" in text or "模型尚未配置" in text:
        return _error_result(
            question,
            "LLMNotConfigured",
            "知识图谱已连接，但问答模型尚未配置；请先在网页的模型设置中保存配置。",
        )
    return _error_result(
        question,
        "KnowledgeGraphUnavailable",
        "知识图谱服务不可用；请检查 Neo4j 是否启动以及连接配置是否正确。",
    )


def query_knowledge_graph(question: str, top_k: int = 5) -> dict[str, Any]:
    """Query the configured Neo4j graph and return a host-compatible result."""
    question = question.strip() if isinstance(question, str) else ""
    if not question:
        return _error_result("", "InvalidQuestion", "知识图谱查询问题不能为空。")
    if type(top_k) is not int or not 1 <= top_k <= 15:
        return _error_result(question, "InvalidTopK", "top_k 必须是 1 到 15 的整数。")

    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        return _error_result(
            question,
            "Neo4jNotConfigured",
            "知识图谱代码已接入，但尚未配置 NEO4J_URI、NEO4J_USER 和 NEO4J_PASSWORD。",
        )

    try:
        driver = get_driver()
        driver.verify_connectivity()
        result = rag_query(question, top_k=top_k)
    except Exception as exc:  # noqa: BLE001 - plugin boundary
        return _runtime_error(question, exc)

    evidence = [
        {
            "rank": source["index"],
            "paper_id": source.get("paper_id", ""),
            "title": source.get("title", ""),
        }
        for source in result.get("sources", [])
    ]
    return {
        "schema_version": "1.0",
        "status": "ok",
        "skill_id": SKILL_ID,
        "data": {
            "question": result["question"],
            "answer": result["answer"],
            "keywords": result.get("keywords", []),
            "retrieved": result.get("retrieved", 0),
            "method": result.get("method", "none"),
            "sources": result.get("sources", []),
        },
        "evidence": evidence,
        "warnings": [],
    }


async def handle(payload: dict[str, Any]) -> dict[str, Any]:
    """Registry entrypoint; map the host workflow message to a graph query."""
    if not isinstance(payload, dict):
        raise ValueError("payload 必须为对象")
    allowed = {"question", "top_k", "message", "scenario", "goals", "round", "previous"}
    if set(payload) - allowed:
        raise ValueError("包含不支持的知识图谱输入字段")
    question = payload.get("question") or payload.get("message") or ""
    top_k = payload.get("top_k", 5)
    return await asyncio.to_thread(query_knowledge_graph, question, top_k)
