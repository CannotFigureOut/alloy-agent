"""Single-JSON retrieval entry point. stdout contains only the tool response."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

SKILL_DIR=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(SKILL_DIR))
from alloy_literature_search import (error_result,resolve_library,run_local,
                                     search_alloy_literature,validate_payload)


def main():
    parser=argparse.ArgumentParser(description='仅检索文献并返回JSON证据和分数，不生成答案')
    parser.add_argument('--query')
    parser.add_argument('--top-k',type=int,default=5)
    parser.add_argument('--language',choices=('zh','en'))
    parser.add_argument('--paper-id')
    parser.add_argument('--mode',choices=('rerank','dense'),default='rerank')
    parser.add_argument('--input-json',action='store_true',help='从stdin读取请求JSON')
    parser.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
    args=parser.parse_args()
    try:
        if args.input_json or args.worker:
            payload=validate_payload(json.load(sys.stdin))
        else:
            payload=validate_payload(dict(query=args.query,top_k=args.top_k,
                                          language=args.language,paper_id=args.paper_id,mode=args.mode))
        response=run_local(payload,resolve_library()) if args.worker else search_alloy_literature(**payload)
    except Exception as exc:
        response=error_result(exc)
    print(json.dumps(response,ensure_ascii=False,allow_nan=False))
    return 0 if response['status']=='ok' else 2


if __name__=='__main__':
    raise SystemExit(main())
