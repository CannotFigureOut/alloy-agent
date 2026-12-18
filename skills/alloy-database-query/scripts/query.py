#!/usr/bin/env python3
"""alloy-database-query 命令行入口：打印单个 JSON 信封。

用法：
    python scripts/query.py --question "6082 抗拉强度平均多少"
    python scripts/query.py --spec '{"kind":"property","property":"抗拉强度","agg":"max","brand":"7075","brand_match":"family","limit":1}'
    python scripts/query.py --sql "SELECT 数值,文献编号,出处 FROM v_性能_室温 LIMIT 3"
    echo '{"kind":"composition","element":"Si","agg":"max","limit":1}' | python scripts/query.py --stdin
    python scripts/query.py --describe
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import alloy_database_query as core  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="只读查询铝合金数据库，输出 JSON 结果")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--question", "-q", help="中文自然语言问题")
    group.add_argument("--spec", "-s", help="查询规格 JSON 字符串")
    group.add_argument("--sql", help="单条只读 SELECT")
    group.add_argument("--stdin", action="store_true", help="从标准输入读取规格 JSON")
    group.add_argument("--describe", action="store_true", help="输出数据字典")
    parser.add_argument("--max-rows", type=int, default=core.MAX_ROWS_DEFAULT)
    parser.add_argument("--db", help="数据库路径（默认仓库根目录 data/alloy.db）")
    parser.add_argument("--indent", type=int, default=2, help="JSON 缩进，0 表示紧凑输出")
    args = parser.parse_args(argv)

    if args.describe:
        payload = core.describe_database(Path(args.db) if args.db else None)
        code = 0
    else:
        spec = None
        if args.spec:
            try:
                spec = json.loads(args.spec)
            except json.JSONDecodeError as exc:
                print(json.dumps({"status": "error",
                                  "error": {"code": "InvalidJson", "message": str(exc)}},
                                 ensure_ascii=False))
                return 2
        if args.stdin:
            try:
                spec = json.load(sys.stdin)
            except json.JSONDecodeError as exc:
                print(json.dumps({"status": "error",
                                  "error": {"code": "InvalidJson", "message": str(exc)}},
                                 ensure_ascii=False))
                return 2
        payload = core.query_database(question=args.question, sql=args.sql, query=spec,
                                      max_rows=args.max_rows, db_path=args.db)
        code = 0 if payload.get("status") == "ok" else 1

    indent = args.indent or None
    print(json.dumps(payload, ensure_ascii=False, indent=indent, default=str))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
