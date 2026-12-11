"""Synchronize the bundled literature Markdown collection into Neo4j.

This module deliberately lives inside the skill so the host application stays
independent of Neo4j. It can be used as a CLI or imported by an administrator.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path
from typing import Any, Callable

from .config import get_driver, get_settings

DEFAULT_SOURCE_DIR = (
    Path(__file__).resolve().parents[1]
    / "alloy-literature-search"
    / "runtime"
    / "sources"
)


def source_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def title_from_markdown(text: str, fallback: str) -> str:
    """Return the first Markdown H1/H2 title, otherwise the paper id."""
    for line in text.splitlines()[:80]:
        match = re.match(r"^\s*#{1,2}\s+(.+?)\s*$", line)
        if match:
            title = re.sub(r"\s+#+\s*$", "", match.group(1)).strip()
            if title:
                return title[:500]
    return fallback


def discover_markdown(source_dir: str | Path | None = None) -> list[Path]:
    root = Path(source_dir or DEFAULT_SOURCE_DIR).expanduser().resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"文献源目录不存在：{root}")
    return sorted(path for path in root.glob("*.md") if path.is_file())


def _stored_hash(driver: Any, database: str | None, paper_id: str) -> str | None:
    cypher = """
    MATCH (l:Literature {paper_id: $paper_id})
    RETURN l.source_sha256 AS source_sha256
    LIMIT 1
    """
    with driver.session(database=database) as session:
        record = session.run(cypher, paper_id=paper_id).single()
    return record.get("source_sha256") if record else None


def _mark_synced(
    driver: Any,
    database: str | None,
    paper_id: str,
    digest: str,
    source_file: str,
) -> None:
    cypher = """
    MERGE (l:Literature {paper_id: $paper_id})
    SET l.source_sha256 = $source_sha256,
        l.source_file = $source_file,
        l.synced_at = datetime()
    """
    with driver.session(database=database) as session:
        session.run(
            cypher,
            paper_id=paper_id,
            source_sha256=digest,
            source_file=source_file,
        ).consume()


def sync_library(
    source_dir: str | Path | None = None,
    *,
    limit: int | None = None,
    force: bool = False,
    dry_run: bool = False,
    continue_on_error: bool = True,
    builder: Callable[..., dict[str, Any]] | None = None,
    driver: Any | None = None,
) -> dict[str, Any]:
    """Build/update Neo4j knowledge from the shared semantic-search sources.

    A source hash is stored on each ``Literature`` node. Unchanged papers are
    skipped on later runs, which keeps repeated team deployments inexpensive.
    ``dry_run`` only discovers files and never requires Neo4j or an API key.
    """
    files = discover_markdown(source_dir)
    if limit is not None:
        if type(limit) is not int or limit < 0:
            raise ValueError("limit 必须是非负整数或 None")
        files = files[:limit]

    summary: dict[str, Any] = {
        "source_dir": str(Path(source_dir or DEFAULT_SOURCE_DIR).resolve()),
        "discovered": len(discover_markdown(source_dir)),
        "selected": len(files),
        "synced": 0,
        "skipped": 0,
        "failed": 0,
        "dry_run": dry_run,
        "results": [],
        "errors": [],
    }
    if dry_run:
        summary["papers"] = [path.stem for path in files]
        return summary

    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        raise RuntimeError(
            "Neo4j 尚未配置：请设置 NEO4J_URI、NEO4J_USER、NEO4J_PASSWORD。"
        )
    if not settings.llm_configured:
        raise RuntimeError(
            "知识抽取模型尚未配置：请在网页模型设置中保存 API，或设置 LLM_API_KEY。"
        )

    graph = driver or get_driver()
    graph.verify_connectivity()
    if builder is None:
        from .kg_builder import build_knowledge_graph

        builder = build_knowledge_graph

    for path in files:
        paper_id = path.stem
        try:
            digest = source_sha256(path)
            if not force and _stored_hash(graph, settings.neo4j_database, paper_id) == digest:
                summary["skipped"] += 1
                continue
            markdown = path.read_text(encoding="utf-8-sig", errors="replace")
            if not markdown.strip():
                raise ValueError("Markdown 文件为空")
            result = builder(
                markdown,
                paper_id,
                title_from_markdown(markdown, paper_id),
                source_file=str(path),
            )
            _mark_synced(
                graph,
                settings.neo4j_database,
                paper_id,
                digest,
                str(path),
            )
            summary["synced"] += 1
            summary["results"].append(result)
        except Exception as exc:  # noqa: BLE001 - batch boundary
            summary["failed"] += 1
            summary["errors"].append(
                {"paper_id": paper_id, "error_type": type(exc).__name__}
            )
            if not continue_on_error:
                raise
    return summary


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="把语义检索文献库中的 Markdown 增量同步到 Neo4j 知识图谱。"
    )
    parser.add_argument("--source-dir", type=Path, default=DEFAULT_SOURCE_DIR)
    parser.add_argument("--limit", type=int, default=None, help="仅处理前 N 篇")
    parser.add_argument("--force", action="store_true", help="忽略来源哈希，强制重建")
    parser.add_argument("--dry-run", action="store_true", help="只列出待处理文献")
    parser.add_argument(
        "--fail-fast", action="store_true", help="任一文献失败后立即停止"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        result = sync_library(
            args.source_dir,
            limit=args.limit,
            force=args.force,
            dry_run=args.dry_run,
            continue_on_error=not args.fail_fast,
        )
    except Exception as exc:  # noqa: BLE001 - CLI boundary
        print(f"同步失败（{type(exc).__name__}）：{exc}")
        return 1
    print(
        "知识图谱同步完成："
        f"发现 {result['discovered']}，选择 {result['selected']}，"
        f"写入 {result['synced']}，跳过 {result['skipped']}，失败 {result['failed']}。"
    )
    if result.get("papers"):
        print("待处理：" + ", ".join(result["papers"]))
    return 1 if result["failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
