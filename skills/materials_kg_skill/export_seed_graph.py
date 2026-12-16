import os
from pathlib import Path


def _load_env():
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env()

import gzip
import json

from config import get_settings, get_driver

BASE_DIR = Path(__file__).resolve().parent
OUT_DIR = BASE_DIR / "seed_data"
OUT_FILE = OUT_DIR / "graph_seed.json.gz"


def clean_props(props: dict) -> dict:
    out = {}
    for k, v in (props or {}).items():
        if k in ("updated_at", "created_at"):
            continue
        if isinstance(v, (str, int, float, bool)) or v is None:
            out[k] = v
        elif isinstance(v, list):
            out[k] = [x if isinstance(x, (str, int, float, bool)) else str(x) for x in v]
        else:
            out[k] = str(v)
    return out


def main():
    s = get_settings()
    driver = get_driver()

    with driver.session(database=s.neo4j_database) as session:
        node_rows = session.run("""
            MATCH (n)
            WHERE n:Literature OR n:Knowledge OR n:Material
               OR n:Property OR n:Value OR n:Process
            RETURN labels(n)[0] AS label,
                   CASE
                       WHEN n:Literature THEN n.paper_id
                       WHEN n:Knowledge THEN n.uid
                       ELSE n.name
                   END AS key_value,
                   properties(n) AS props
        """).data()

        rel_rows = session.run("""
            MATCH (a)-[r]->(b)
            WHERE (a:Literature OR a:Knowledge OR a:Material OR a:Property OR a:Value OR a:Process)
              AND (b:Literature OR b:Knowledge OR b:Material OR b:Property OR b:Value OR b:Process)
            RETURN labels(a)[0] AS start_label,
                   CASE
                       WHEN a:Literature THEN a.paper_id
                       WHEN a:Knowledge THEN a.uid
                       ELSE a.name
                   END AS start_key,
                   labels(b)[0] AS end_label,
                   CASE
                       WHEN b:Literature THEN b.paper_id
                       WHEN b:Knowledge THEN b.uid
                       ELSE b.name
                   END AS end_key,
                   type(r) AS rel_type,
                   properties(r) AS props
        """).data()

    nodes = [
        {"label": r["label"], "key_value": r["key_value"], "props": clean_props(r["props"])}
        for r in node_rows if r["label"] and r["key_value"]
    ]
    rels = [
        {
            "start_label": r["start_label"],
            "start_key": r["start_key"],
            "end_label": r["end_label"],
            "end_key": r["end_key"],
            "rel_type": r["rel_type"],
            "props": clean_props(r["props"]),
        }
        for r in rel_rows if r["start_key"] and r["end_key"] and r["rel_type"]
    ]

    OUT_DIR.mkdir(exist_ok=True)
    payload = json.dumps(
        {"nodes": nodes, "relationships": rels},
        ensure_ascii=False,
        separators=(",", ":"),
    )
    with gzip.open(OUT_FILE, "wt", encoding="utf-8") as f:
        f.write(payload)
    print(f"已导出 {len(nodes)} 个节点，{len(rels)} 条关系 -> {OUT_FILE}")


if __name__ == "__main__":
    main()