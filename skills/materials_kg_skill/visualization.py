"""Read-only knowledge-graph snapshots for the AlloyPilot web UI."""
from __future__ import annotations

from collections import Counter
from typing import Any

from .config import get_driver, get_settings


class Neo4jNotConfigured(RuntimeError):
    """连接参数缺失（不是服务未启动），调用方据此给出不同的提示。"""


GRAPH_CYPHER = """
MATCH (source)-[relationship]->(target)
WITH source, relationship, target LIMIT $limit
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
WHERE ($perspective IS NULL OR $perspective IN l.perspectives)
  AND ($direction IS NULL OR $direction IN l.directions)
  AND (size($paper_ids) = 0 OR coalesce(l.paper_id, toString(id(l))) IN $paper_ids)
RETURN id(l) AS node_id,
       coalesce(l.paper_id, toString(id(l))) AS paper_id,
       coalesce(l.title, l.paper_id, '未命名文献') AS title
ORDER BY title, paper_id
"""

# Keep each article's statement IDs separately. Only the sampled statements
# are hydrated; shared material/property links are outside the article scope.
SUBGRAPH_CYPHER = """
UNWIND $root_ids AS root_id
MATCH (l:Literature) WHERE id(l) = root_id
OPTIONAL MATCH (l)-[:REPORTS]->(k)
RETURN root_id, collect(id(k))[..$statement_probe] AS statement_ids
"""

STATEMENT_NODES_CYPHER = """
UNWIND $statement_ids AS statement_id
MATCH (k) WHERE id(k) = statement_id
OPTIONAL MATCH (k)-[r:ABOUT_MATERIAL|HAS_PROPERTY]->(entity)
WITH k, collect(CASE WHEN entity IS NOT NULL THEN {
    id: id(entity), kind: head(labels(entity)), label: entity.name,
    paper_id: entity.paper_id, relation: type(r)
} END)[..$entity_probe] AS entities
RETURN id(k) AS id, head(labels(k)) AS kind,
       left(coalesce(k.statement, k.name, ''), 240) AS label, k.paper_id AS paper_id,
       entities
"""


def _text(value: Any, fallback: str = "") -> str:
    return str(value) if value is not None else fallback


def _rows(query: str, **params: Any) -> list[dict[str, Any]]:
    from neo4j import Query

    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        raise Neo4jNotConfigured("Neo4j 尚未配置：缺少 NEO4J_URI 或 NEO4J_PASSWORD")
    driver = get_driver()
    with driver.session(database=settings.neo4j_database) as session:
        return [record.data() for record in session.run(Query(query, timeout=10), **params)]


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

    from neo4j import Query

    settings = get_settings(refresh=True)
    if not settings.neo4j_configured:
        raise Neo4jNotConfigured("Neo4j 尚未配置：缺少 NEO4J_URI 或 NEO4J_PASSWORD")

    driver = get_driver()
    with driver.session(database=settings.neo4j_database) as session:
        rows = [record.data() for record in session.run(Query(GRAPH_CYPHER, timeout=10), limit=limit)]
        total_relationships = int(
            session.run(Query("MATCH ()-[r]->() RETURN count(r) AS count", timeout=10)).single()["count"]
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


def list_papers(direction: str, perspective: str | None = None) -> list[dict[str, str]]:
    """Return the papers at the intersection of the selected filters."""
    direction = (direction or "").strip()
    if not direction:
        raise ValueError("direction 不能为空")
    return [
        {"paper_id": str(row["paper_id"]), "title": row["title"]}
        for row in _rows(PAPERS_CYPHER, direction=direction, perspective=perspective, paper_ids=[])
    ]


def subgraph_snapshot(
    paper_ids: list[str], limit: int = 500, *,
    perspective: str | None = None, direction: str | None = None,
) -> dict[str, Any]:
    """Keep every matching paper and bound its detail expansion independently."""
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("limit 必须是 1 到 1000 的整数")
    cleaned = list(dict.fromkeys(pid.strip() for pid in paper_ids if pid.strip()))
    papers = _rows(PAPERS_CYPHER, paper_ids=cleaned, perspective=perspective, direction=direction)
    nodes = {
        str(paper["node_id"]): {
            "id": str(paper["node_id"]), "kind": "Literature",
            "label": str(paper["title"])[:240], "paper_id": str(paper["paper_id"]),
        }
        for paper in papers
    }
    links = {}
    truncated = False

    def connect(parent, child, relation):
        node_id = str(child["id"])
        nodes[node_id] = {
            "id": node_id, "kind": child.get("kind") or "Node",
            "label": str(child.get("label") or node_id)[:240],
            "paper_id": child.get("paper_id") or "",
        }
        key = (parent, node_id, relation)
        if key not in links:
            links[key] = {"id": f"link-{len(links)}", "source": parent, "target": node_id, "type": relation}
        return node_id

    if papers:
        per_paper = max(1, limit // len(papers))
        entity_limit = min(3, max(0, per_paper - 1))
        statement_limit = min(40, per_paper // (1 + entity_limit))
        roots = _rows(
            SUBGRAPH_CYPHER, root_ids=[paper["node_id"] for paper in papers],
            statement_probe=statement_limit + 1,
        )
        chosen = {row["root_id"]: row["statement_ids"][:statement_limit] for row in roots}
        truncated = any(len(row["statement_ids"]) > statement_limit for row in roots)
        statement_ids = list(dict.fromkeys(statement_id for ids in chosen.values() for statement_id in ids))
        if statement_ids:
            statements = {row["id"]: row for row in _rows(
                STATEMENT_NODES_CYPHER, statement_ids=statement_ids, entity_probe=entity_limit + 1,
            )}
            for root_id, ids in chosen.items():
                for statement_id in ids:
                    statement = statements.get(statement_id)
                    if statement is None:
                        continue
                    parent = connect(str(root_id), statement, "REPORTS")
                    entities = statement["entities"]
                    truncated |= len(entities) > entity_limit
                    for entity in entities[:entity_limit]:
                        connect(parent, entity, entity["relation"])


    return {
        "nodes": list(nodes.values()),
        "links": list(links.values()),
        "stats": dict(sorted(Counter(node["kind"] for node in nodes.values()).items())),
        "shown_relationships": len(links),
        "total_relationships": None if truncated else len(links),
        "truncated": truncated,
        "paper_ids": [str(paper["paper_id"]) for paper in papers],
    }
