"""Command-line entry point. Run with the project's local Python environment."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from semantic_db.model import DEFAULT_MODEL_DIR, load_encoder
from semantic_db.pipeline import build_database, evaluate_retrieval, export_database, validate_store
from semantic_db.service import DEFAULT_DB, SemanticKnowledgeBase
from semantic_db.store import SemanticStore


def display_response(response: dict) -> None:
    print(response["notice"])
    if not response["evidence"]:
        print("没有可检索的分片。")
    for index, hit in enumerate(response["evidence"], 1):
        if hit.get('score_type') == 'reranker_logit':
            score_label=f"相关性={hit['rerank_score']:.4f} | 锚点向量相似度={hit['embedding_score']:.4f}"
        else:
            score_label=f"相似度={hit['score']:.4f}"
        print(f"\n[{index}] {score_label} | {hit['citation']}")
        print(f"语言: {hit.get('language') or '未标注'} | 章节: {hit['section_path'] or '未标注章节'}")
        print(hit["text"].strip())
        for note in hit["quality_notes"]:
            print(f"原文说明: {note}")


def main():
    parser = argparse.ArgumentParser(description="铝合金文献语义数据库（本地向量模型）")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--model-dir", type=Path, default=DEFAULT_MODEL_DIR)
    parser.add_argument('--retrieval-mode',choices=('rerank','dense'),default='rerank',
                        help='默认本地多路召回与重排序；dense用于对照原始向量检索')
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="从选定的Markdown文献构建数据库")
    build.add_argument("--rebuild", action="store_true")
    search = sub.add_parser("search", help="自然语言检索原文段落")
    search.add_argument("query")
    search.add_argument("--top-k", type=int, default=5)
    search.add_argument("--paper-id", default=None)
    search.add_argument("--language", choices=("zh", "en"), default=None,
                        help="只检索指定语言的文献；默认同时检索中英文，与提问语言无关")
    search.add_argument("--json", action="store_true")
    interactive = sub.add_parser("interactive", help="连续输入中文或英文问题进行检索")
    interactive.add_argument("--language", choices=("zh", "en"), default=None,
                             help="限定文献语言；默认同时检索中英文")
    sub.add_parser("stats", help="显示文献数/分片数/模型信息")
    sub.add_parser("validate", help="核验全部来源坐标、token预算与向量")
    sub.add_parser("evaluate", help="运行带出处的冒烟检索问题")
    sub.add_parser("export", help="导出JSON/JSONL/NPY")
    args = parser.parse_args()
    if args.command != "build" and not args.db.is_file():
        parser.error(f"数据库不存在，请先 build: {args.db}")
    if args.command == "build":
        report = build_database(args.db, model_dir=args.model_dir, rebuild=args.rebuild)
        print(json.dumps({"passed": report["passed"], "database": str(args.db), "stats": report["stats"]}, ensure_ascii=False, indent=2))
    elif args.command == "search":
        response = SemanticKnowledgeBase(args.db, args.model_dir,retrieval_mode=args.retrieval_mode).search(
            args.query, args.top_k, args.paper_id, language=args.language)
        if args.json:
            print(json.dumps(response, ensure_ascii=False, indent=2))
        else:
            display_response(response)
    elif args.command == "interactive":
        print("铝合金文献检索：支持中文或英文提问，每次显示3个相关段落；输入 q 退出。")
        print(f"文献语言：{args.language or '中英文混合'}")
        print("正在加载本地编码模型……")
        print('检索方式：' + ('多路召回＋本地重排序；首次查询需要加载重排序模型。' if args.retrieval_mode=='rerank' else '原始向量检索（对照模式）。'))
        kb = SemanticKnowledgeBase(args.db, args.model_dir,retrieval_mode=args.retrieval_mode)
        while True:
            try:
                query = input("\n你的问题 > ").strip()
                if query.lower() in {"q", "quit", "exit"}:
                    break
                if query:
                    display_response(kb.search(query, top_k=3, language=args.language))
            except (EOFError, KeyboardInterrupt):
                print("\n已退出。")
                break
            except ValueError as exc:
                print(f"未能查询：{exc}")
    elif args.command == "evaluate":
        report = evaluate_retrieval(args.db, args.model_dir,retrieval_mode=args.retrieval_mode)
        print(json.dumps({k: v for k, v in report.items() if k != "cases"}, ensure_ascii=False, indent=2))
    elif args.command == "export":
        print(json.dumps(export_database(args.db), ensure_ascii=False, indent=2))
    else:
        with SemanticStore(args.db) as store:
            result = store.stats() if args.command == "stats" else validate_store(store, load_encoder(args.model_dir))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if args.command == "validate" and not result["passed"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
