"""Read-only knowledge-graph snapshots for the AlloyPilot web UI."""
from __future__ import annotations

from collections import Counter
from typing import Any

from .config import get_driver, get_settings


class Neo4jNotConfigured(RuntimeError):
    """连接参数缺失（不是服务未启动），调用方据此给出不同的提示。"""


GRAPH_CYPHER = """
MATCH (source)-[relationship]->(target)
RETURN id(source) AS source_id,
       head(labels(source)) AS source_kind,
       coalesce(source.name, source.title, source.statement,
                source.paper_id, source.uid, toString(id(source))) AS source_label,
       coalesce(source.paper_id, '') AS source_paper_id,
       id(target) AS target_id,
       head(labels(target)) AS target_kind,
       coalesce(target.name, target.title, target.statement,
                target.paper_id, target.uid, toString(id(target))) AS target_label,
       coalesce(target.paper_id, '') AS target_paper_id,
       type(relationship) AS relationship_type
ORDER BY source_kind, source_label, relationship_type, target_label
LIMIT $limit
"""


PERSPECTIVES_CYPHER = """
MATCH (l:Literature)
UNWIND l.perspectives AS perspective
WITH DISTINCT perspective
WHERE perspective IS NOT NULL AND perspective <> ''
RETURN perspective
ORDER BY perspective
"""

DIRECTIONS_CYPHER = """
MATCH (l:Literature)
WHERE $perspective IN l.perspectives
UNWIND l.directions AS direction
WITH DISTINCT direction
WHERE direction IS NOT NULL AND direction <> ''
RETURN direction
ORDER BY direction
"""

PAPERS_CYPHER = """
MATCH (l:Literature)
WHERE $direction IN l.directions
RETURN coalesce(l.paper_id, toString(id(l))) AS paper_id,
       coalesce(l.title, l.paper_id, '未命名文献') AS title
ORDER BY title
"""

SUBGRAPH_CYPHER = """
MATCH (l:Literature)-[:REPORTS]->(:Knowledge)-[r]->(b)
WHERE l.paper_id IN $paper_ids AND (b:Material OR b:Property)
RETURN id(l) AS source_id, 'Literature' AS source_kind,
       coalesce(l.title, l.paper_id, toString(id(l))) AS source_label,
       coalesce(l.paper_id, '') AS source_paper_id,
       id(b) AS target_id, head(labels(b)) AS target_kind,
       coalesce(b.name, toString(id(b))) AS target_label,
       coalesce(b.paper_id, '') AS target_paper_id,
       type(r) AS relationship_type
UNION
MATCH (l:Literature)-[:REPORTS]->(:Knowledge)-[:ABOUT_MATERIAL]->(m:Material)-[r:PROCESSED_BY]->(p:Process)
WHERE l.paper_id IN $paper_ids
RETURN id(m) AS source_id, 'Material' AS source_kind,
       coalesce(m.name, toString(id(m))) AS source_label,
       coalesce(m.paper_id, '') AS source_paper_id,
       id(p) AS target_id, 'Process' AS target_kind,
       coalesce(p.name, toString(id(p))) AS target_label,
       coalesce(p.paper_id, '') AS target_paper_id,
       type(r) AS relationship_type
UNION
MATCH (l:Literature)-[:REPORTS]->(:Knowledge)-[:HAS_PROPERTY]->(pr:Property)-[r:HAS_VALUE]->(v:Value)
WHERE l.paper_id IN $paper_ids
RETURN id(pr) AS source_id, 'Property' AS source_kind,
       coalesce(pr.name, toString(id(pr))) AS source_label,
       coalesce(pr.paper_id, '') AS source_paper_id,
       id(v) AS target_id, 'Value' AS target_kind,
       coalesce(v.name, toString(id(v))) AS target_label,
       coalesce(v.paper_id, '') AS target_paper_id,
       type(r) AS relationship_type
LIMIT $limit
"""


def _text(value: Any, fallback: str = "") -> str:
    return str(value) if value is not None else fallback


def _rows(query: str, **params: Any) -> list[dict[str, Any]]:
    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        raise Neo4jNotConfigured("Neo4j 尚未配置：缺少 NEO4J_URI 或 NEO4J_PASSWORD")
    driver = get_driver()
    driver.verify_connectivity()
    with driver.session(database=settings.neo4j_database) as session:
        return [record.data() for record in session.run(query, **params)]


def _node(row: dict[str, Any], prefix: str) -> dict[str, str]:
    node_id = _text(row.get(f"{prefix}_id"))
    label = _text(row.get(f"{prefix}_label"), node_id).strip() or node_id
    return {
        "id": node_id,
        "kind": _text(row.get(f"{prefix}_kind"), "Node") or "Node",
        "label": label[:240],
        "paper_id": _text(row.get(f"{prefix}_paper_id")),
    }


def graph_snapshot(limit: int = 500) -> dict[str, Any]:
    """Return a safe, JSON-serializable node/link snapshot from Neo4j."""
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("limit 必须是 1 到 1000 的整数")

    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        raise Neo4jNotConfigured("Neo4j 尚未配置：缺少 NEO4J_URI 或 NEO4J_PASSWORD")

    driver = get_driver()
    driver.verify_connectivity()
    with driver.session(database=settings.neo4j_database) as session:
        rows = [record.data() for record in session.run(GRAPH_CYPHER, limit=limit)]
        total_relationships = int(
            session.run("MATCH ()-[r]->() RETURN count(r) AS count").single()["count"]
        )

    nodes: dict[str, dict[str, str]] = {}
    links: list[dict[str, str]] = []
    for index, row in enumerate(rows):
        source = _node(row, "source")
        target = _node(row, "target")
        nodes[source["id"]] = source
        nodes[target["id"]] = target
        links.append(
            {
                "id": f"link-{index}",
                "source": source["id"],
                "target": target["id"],
                "type": _text(row.get("relationship_type"), "RELATED_TO"),
            }
        )

    ordered_nodes = sorted(nodes.values(), key=lambda item: (item["kind"], item["label"]))
    kind_counts = Counter(node["kind"] for node in ordered_nodes)
    return {
        "nodes": ordered_nodes,
        "links": links,
        "stats": dict(sorted(kind_counts.items())),
        "shown_relationships": len(links),
        "total_relationships": total_relationships,
        "truncated": total_relationships > len(links),
    }


def list_perspectives() -> list[str]:
    """Return the distinct macro perspectives assigned to Literature nodes."""
    return [
        str(row["perspective"])
        for row in _rows(PERSPECTIVES_CYPHER)
        if row.get("perspective")
    ]


def list_directions(perspective: str) -> list[str]:
    """Return the research directions under one perspective."""
    perspective = (perspective or "").strip()
    if not perspective:
        raise ValueError("perspective 不能为空")
    return [
        str(row["direction"])
        for row in _rows(DIRECTIONS_CYPHER, perspective=perspective)
        if row.get("direction")
    ]


def list_papers(direction: str) -> list[dict[str, str]]:
    """Return the Literature papers tagged with one research direction."""
    direction = (direction or "").strip()
    if not direction:
        raise ValueError("direction 不能为空")
    papers: list[dict[str, str]] = []
    for row in _rows(PAPERS_CYPHER, direction=direction):
        paper_id = _text(row.get("paper_id")).strip()
        if not paper_id:
            continue
        papers.append(
            {
                "paper_id": paper_id,
                "title": _text(row.get("title"), paper_id).strip() or paper_id,
            }
        )
    return papers


def subgraph_snapshot(paper_ids: list[str], limit: int = 500) -> dict[str, Any]:
    """Return an aggregated knowledge subgraph for the selected papers."""
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("limit 必须是 1 到 1000 的整数")
    cleaned = list(
        dict.fromkeys(str(pid).strip() for pid in paper_ids or [] if str(pid).strip())
    )
    if not cleaned:
        raise ValueError("paper_ids 不能为空")

    rows = _rows(SUBGRAPH_CYPHER, paper_ids=cleaned, limit=limit + 1)
    truncated = len(rows) > limit
    rows = rows[:limit]

    nodes: dict[str, dict[str, str]] = {}
    links: list[dict[str, str]] = []
    for index, row in enumerate(rows):
        source = _node(row, "source")
        target = _node(row, "target")
        nodes[source["id"]] = source
        nodes[target["id"]] = target
        links.append(
            {
                "id": f"link-{index}",
                "source": source["id"],
                "target": target["id"],
                "type": _text(row.get("relationship_type"), "RELATED_TO"),
            }
        )

    ordered_nodes = sorted(nodes.values(), key=lambda item: (item["kind"], item["label"]))
    kind_counts = Counter(node["kind"] for node in ordered_nodes)
    return {
        "nodes": ordered_nodes,
        "links": links,
        "stats": dict(sorted(kind_counts.items())),
        "shown_relationships": len(links),
        "total_relationships": None if truncated else len(links),
        "truncated": truncated,
        "paper_ids": cleaned,
    }
