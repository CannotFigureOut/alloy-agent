import gzip
import json
import re
from collections import defaultdict
from pathlib import Path

SEED_GZ = Path(__file__).resolve().parent / "seed_data" / "graph_seed.json.gz"


def norm(s):
    # 比 re.sub 快很多：只处理空格、换行、制表符
    if not s:
        return ""
    s = str(s).lower()
    for ch in (" ", "\n", "\r", "\t"):
        s = s.replace(ch, "")
    return s


def main():
    print("1) 读取 graph_seed.json.gz ...")
    with gzip.open(SEED_GZ, "rt", encoding="utf-8") as f:
        data = json.load(f)

    nodes = data.get("nodes", [])
    rels = data.get("relationships", [])
    print(f"   节点 {len(nodes)}，关系 {len(rels)}")

    # 1. 修复 Knowledge key_value 并缓存归一化文本
    knowledge_nodes = []
    knowledge_by_paper = defaultdict(list)  # paper_id -> [(uid, norm_text)]

    print("2) 扫描 Knowledge 节点 ...")
    for n in nodes:
        if n.get("label") == "Knowledge":
            props = n.get("props") or {}
            uid = props.get("uid") or n.get("key_value")
            uid = str(uid)
            n["key_value"] = uid
            props["uid"] = uid

            paper_id = str(props.get("paper_id") or "")
            text = f"{props.get('statement') or ''} {props.get('evidence') or ''}"
            n_text = norm(text)

            if paper_id:
                knowledge_by_paper[paper_id].append((uid, n_text))

            knowledge_nodes.append(n)

    print(f"   Knowledge 节点 {len(knowledge_nodes)}")

    # 2. 分类原有关系
    new_rels = []
    about_mat_rows = []
    has_prop_rows = []

    for r in rels:
        sl = r.get("start_label")
        el = r.get("end_label")
        rt = r.get("rel_type")

        if "Knowledge" not in (sl, el):
            new_rels.append(r)
        elif rt == "ABOUT_MATERIAL" and sl == "Knowledge":
            about_mat_rows.append(r)
        elif rt == "HAS_PROPERTY" and sl == "Knowledge":
            has_prop_rows.append(r)
        # REPORTS 稍后统一重建

    # 3. 重建 REPORTS
    print("3) 重建 REPORTS ...")
    for n in knowledge_nodes:
        props = n.get("props") or {}
        pid = props.get("paper_id")
        uid = n.get("key_value")
        if pid and uid:
            new_rels.append({
                "start_label": "Literature",
                "start_key": str(pid),
                "end_label": "Knowledge",
                "end_key": str(uid),
                "rel_type": "REPORTS",
                "props": {},
            })

    # 4. 按文本匹配重建 ABOUT_MATERIAL / HAS_PROPERTY
    def attach_by_text(rows, end_label, rel_type):
        print(f"4) 匹配 {rel_type}，共 {len(rows)} 条 ...")
        matched = 0
        unmatched = 0
        total = len(rows)

        for idx, r in enumerate(rows):
            pid = str(r.get("start_key") or "")
            target_name = str(r.get("end_key") or "")
            cands = knowledge_by_paper.get(pid, [])

            if not cands or not target_name:
                unmatched += 1
                continue

            t_norm = norm(target_name)
            if not t_norm:
                unmatched += 1
                continue

            hits = []
            for uid, n_text in cands:
                if t_norm in n_text:
                    hits.append(uid)

            if hits:
                for uid in hits:
                    new_rels.append({
                        "start_label": "Knowledge",
                        "start_key": uid,
                        "end_label": end_label,
                        "end_key": target_name,
                        "rel_type": rel_type,
                        "props": {},
                    })
                matched += 1
            else:
                unmatched += 1

            if (idx + 1) % 10000 == 0 or (idx + 1) == total:
                print(f"   {rel_type}: {idx + 1}/{total}  matched={matched} unmatched={unmatched}")

        print(f"   {rel_type} 完成: matched_rows={matched}, unmatched_rows={unmatched}")

    attach_by_text(about_mat_rows, "Material", "ABOUT_MATERIAL")
    attach_by_text(has_prop_rows, "Property", "HAS_PROPERTY")

    # 5. 写出
    print("5) 写出修复后的 graph_seed.json.gz ...")
    out = {"nodes": nodes, "relationships": new_rels}
    payload = json.dumps(out, ensure_ascii=False, separators=(",", ":"))

    with gzip.open(SEED_GZ, "wt", encoding="utf-8") as f:
        f.write(payload)

    print(f"修复完成: nodes={len(nodes)}, relationships={len(new_rels)}")


if __name__ == "__main__":
    main()