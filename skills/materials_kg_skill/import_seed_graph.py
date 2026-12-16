import os
from pathlib import Path


def _load_env():
    """不依赖第三方库，手动读取当前目录的 .env 文件。"""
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
import sys
from collections import defaultdict

from config import get_settings, get_driver
from kg_builder import ensure_indexes

BASE_DIR = Path(__file__).resolve().parent
SEED_JSON = BASE_DIR / "seed_data" / "graph_seed.json"
SEED_GZ = BASE_DIR / "seed_data" / "graph_seed.json.gz"

KEY_BY_LABEL = {
    "Literature": "paper_id",
    "Knowledge": "uid",
    "Material": "name",
    "Property": "name",
    "Value": "name",
    "Process": "name",
}

ALLOWED_RELS = {
    "REPORTS",
    "ABOUT_MATERIAL",
    "HAS_PROPERTY",
    "HAS_VALUE",
    "PROCESSED_BY",
}

BATCH_SIZE = 500


def load_seed_data():
    if SEED_GZ.exists():
        with gzip.open(SEED_GZ, "rt", encoding="utf-8") as f:
            return json.load(f)
    if SEED_JSON.exists():
        return json.loads(SEED_JSON.read_text(encoding="utf-8"))
    raise FileNotFoundError("找不到 seed_data/graph_seed.json(.gz)")


def sanitize_props(props):
    """清理属性，避免 Neo4j 3.5 对空数组/None/嵌套结构报错。"""
    clean = {}
    for k, v in (props or {}).items():
        if v is None:
            continue
        if isinstance(v, list):
            vals = [x for x in v if isinstance(x, (str, int, float, bool))]
            if vals:
                clean[k] = vals
        elif isinstance(v, (str, int, float, bool)):
            clean[k] = v
        else:
            clean[k] = str(v)
    return clean


def chunks(seq, size):
    for i in range(0, len(seq), size):
        yield seq[i:i + size]


def main():
    data = load_seed_data()
    nodes = data.get("nodes", [])
    rels = data.get("relationships", [])

    s = get_settings()
    driver = get_driver()

    # 先建约束和索引，加速 MERGE 并保持与原作者一致
    try:
        ensure_indexes()
        print("基础索引/约束已检查")
    except Exception as e:
        print("基础索引创建跳过：", e)

    extra_constraints = [
        "CREATE CONSTRAINT ON (m:Material) ASSERT m.name IS UNIQUE",
        "CREATE CONSTRAINT ON (p:Property) ASSERT p.name IS UNIQUE",
        "CREATE CONSTRAINT ON (v:Value) ASSERT v.name IS UNIQUE",
        "CREATE CONSTRAINT ON (pr:Process) ASSERT pr.name IS UNIQUE",
    ]

    with driver.session(database=s.neo4j_database) as session:
        for c in extra_constraints:
            try:
                session.run(c)
                print("已创建/确认约束:", c)
            except Exception as e:
                print("约束跳过:", c, "->", str(e).splitlines()[0])

        if "--clear" in sys.argv:
            session.run("MATCH (n) DETACH DELETE n")
            print("已清空现有数据库")

        # 按节点标签分组批量导入
        grouped_nodes = defaultdict(list)
        for n in nodes:
            label = n.get("label")
            if label not in KEY_BY_LABEL:
                continue
            key_value = n.get("key_value")
            if not key_value:
                continue
            grouped_nodes[label].append(
                {
                    "key_value": key_value,
                    "props": sanitize_props(n.get("props")),
                }
            )

        for label, rows in grouped_nodes.items():
            key_field = KEY_BY_LABEL[label]
            total = 0
            for batch in chunks(rows, BATCH_SIZE):
                cypher = f"""
                UNWIND $rows AS row
                MERGE (n:{label} {{{key_field}: row.key_value}})
                SET n += row.props
                """
                session.run(cypher, rows=batch)
                total += len(batch)
            print(f"导入节点 {label}: {total}")

        # 按关系类型分组批量导入
        grouped_rels = defaultdict(list)
        for r in rels:
            sl = r.get("start_label")
            el = r.get("end_label")
            rt = r.get("rel_type")
            sk = r.get("start_key")
            ek = r.get("end_key")
            if sl in KEY_BY_LABEL and el in KEY_BY_LABEL and rt in ALLOWED_RELS and sk and ek:
                grouped_rels[(sl, rt, el)].append(
                    {
                        "start_key": sk,
                        "end_key": ek,
                        "props": sanitize_props(r.get("props")),
                    }
                )

        for (start_label, rel_type, end_label), rows in grouped_rels.items():
            start_key = KEY_BY_LABEL[start_label]
            end_key = KEY_BY_LABEL[end_label]
            total = 0
            total_rows = len(rows)
            for batch in chunks(rows, BATCH_SIZE):
                cypher = f"""
                UNWIND $rows AS row
                MATCH (a:{start_label} {{{start_key}: row.start_key}})
                MATCH (b:{end_label} {{{end_key}: row.end_key}})
                MERGE (a)-[r:{rel_type}]->(b)
                SET r += row.props
                """
                session.run(cypher, rows=batch)
                total += len(batch)
                print(f"  进度 {start_label}-[:{rel_type}]->{end_label}: {total}/{total_rows}", flush=True)
            print(f"导入关系 {start_label}-[:{rel_type}]->{end_label}: {total}", flush=True)

        print("种子图谱导入完成")


if __name__ == "__main__":
    main()