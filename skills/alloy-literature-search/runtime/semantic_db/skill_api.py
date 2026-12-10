"""Retrieval-only contract: ranked quotations, scores and provenance, no LLM."""
from __future__ import annotations

from functools import lru_cache
import threading

from .service import SemanticKnowledgeBase

SKILL_ID = 'alloy-literature-search'
SCHEMA_VERSION = '1.0'


@lru_cache(maxsize=2)
def _engine(mode: str):
    return SemanticKnowledgeBase(retrieval_mode=mode), threading.Lock()


def validate_request(query: str, top_k: int = 5, language: str | None = None,
                     paper_id: str | None = None, mode: str = 'rerank') -> None:
    if not isinstance(query, str) or not query.strip():
        raise ValueError('query必须为非空字符串')
    if type(top_k) is not int or not 1 <= top_k <= 20:
        raise ValueError('top_k必须为1到20的整数')
    if language not in (None, 'zh', 'en'):
        raise ValueError('language只能为null、zh或en')
    if paper_id is not None and (not isinstance(paper_id, str) or not paper_id.strip()):
        raise ValueError('paper_id必须为非空字符串或null')
    if mode not in ('rerank', 'dense'):
        raise ValueError('mode只能为rerank或dense')


def project_evidence(response: dict, *, top_k: int, paper_id: str | None) -> dict:
    """Project the actual retriever output; do not summarize or infer any fact."""
    score_type = response['score_type']
    rows = []
    for rank, hit in enumerate(response['evidence'], 1):
        metadata = hit.get('document_metadata', {})
        similarity = hit.get('embedding_score', hit['score'])
        source = {key:hit.get(key) for key in (
            'source_path','source_sha256','start_char','end_char','start_line','end_line',
            'text_sha256','original_pdf_path','original_pdf_sha256','pdf_page_start','pdf_page_end')}
        row = {
            'rank':rank, 'score':hit['score'], 'score_type':score_type,
            'similarity_score':similarity, 'similarity_type':'cosine',
            'rerank_score':hit.get('rerank_score'),
            'paper_id':hit['paper_id'], 'title':hit['title'],
            'language':hit.get('language'), 'authors':hit.get('authors'),
            'year':hit.get('year'), 'doi':hit.get('doi'),
            'metadata_status':metadata.get('metadata_status'),
            'text':hit['text'], 'citation':hit['citation'], 'source':source,
            'chunk_id':hit['chunk_id'],
            'evidence_id':hit.get('evidence_id',hit['chunk_id']),
            'supporting_chunk_ids':hit.get('supporting_chunk_ids',[hit['chunk_id']]),
            'quality_notes':hit.get('quality_notes',[]),
        }
        rows.append(row)
    if any(rows[i]['score'] < rows[i+1]['score'] for i in range(len(rows)-1)):
        raise RuntimeError('检索结果的排序分数未按降序排列')
    retrieval = response['retrieval']
    ranking = {'mode':retrieval['mode'], 'order':'descending',
               'primary_score_type':score_type,
               'similarity_type':'cosine', 'embedding_model_id':response['model_id']}
    if retrieval.get('reranker'):
        ranking['reranker'] = retrieval['reranker']
    warnings = ['分数表示检索相关性，不是事实置信度；原文与质量说明交由调用方大模型分析。']
    if score_type == 'reranker_logit':
        warnings.append('默认按重排序score降序，similarity_score为锚点余弦，可能不随排名递减。')
    if not rows:
        warnings.append('当前筛选条件下没有返回证据。')
    return {'schema_version':SCHEMA_VERSION, 'status':'ok', 'skill_id':SKILL_ID,
            'data':{'query':response['query'], 'top_k':top_k, 'result_count':len(rows),
                    'filters':{'language':response['language_filter'],'paper_id':paper_id},
                    'ranking':ranking},
            'evidence':rows, 'warnings':warnings}


def search(query: str, top_k: int = 5, language: str | None = None,
           paper_id: str | None = None, mode: str = 'rerank') -> dict:
    validate_request(query,top_k,language,paper_id,mode)
    kb,lock = _engine(mode)
    # The cached retrieval snapshot and its lazy model initialization are shared.
    with lock:
        response = kb.search(query,top_k=top_k,paper_id=paper_id,language=language)
    return project_evidence(response,top_k=top_k,paper_id=paper_id)
