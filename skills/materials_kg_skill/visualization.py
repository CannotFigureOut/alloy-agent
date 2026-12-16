"""Read-only knowledge-graph snapshots for the AlloyPilot web UI."""
from __future__ import annotations

from collections import Counter
from typing import Any

from .config import get_driver, get_settings


class Neo4jNotConfigured(RuntimeError):
    """连接参数缺失（不是服务未启动），调用方据此给出不同的提示。"""


GRAPH_CYPHER = """
MATCH (source)-[relationship]->(target)
RETURN elementId(source) AS source_id,
       head(labels(source)) AS source_kind,
       coalesce(source.name, source.title, source.statement,
                source.paper_id, source.uid, elementId(source)) AS source_label,
       coalesce(source.paper_id, '') AS source_paper_id,
       elementId(target) AS target_id,
       head(labels(target)) AS target_kind,
       coalesce(target.name, target.title, target.statement,
                target.paper_id, target.uid, elementId(target)) AS target_label,
       coalesce(target.paper_id, '') AS target_paper_id,
       type(relationship) AS relationship_type
ORDER BY source_kind, source_label, relationship_type, target_label
LIMIT $limit
"""


def _text(value: Any, fallback: str = "") -> str:
    return str(value) if value is not None else fallback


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
