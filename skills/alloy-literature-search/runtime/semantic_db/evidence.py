"""Expand a retrieved chunk to a bounded, exact interval of the same source."""
from __future__ import annotations

import hashlib


def evidence_window(hit: dict, chunks: list[dict], source: str, document: dict,
                    query: str, reranker, radius: int = 1) -> dict:
    """Keep source bytes semantically untouched and recompute all provenance.

    Title is model context only, never inserted into the quoted source. Every
    accepted window is checked against the pair model's real tokenizer budget.
    """
    index=hit['chunk_index']
    if index<0 or index>=len(chunks) or chunks[index]['chunk_id']!=hit['chunk_id']:
        raise ValueError('Candidate is not aligned with source chunks')
    start,end=hit['start_char'],hit['end_char']
    title=document.get('title') or ''
    title=title[:250]

    def model_text(a,b):
        return f'Title: {title}\n\n{source[a:b]}' if title else source[a:b]

    # A pathological title must not displace the original passage.
    while title and reranker.pair_token_count(query,model_text(start,end))>reranker.max_tokens:
        title=title[:len(title)//2]
    if reranker.pair_token_count(query,model_text(start,end))>reranker.max_tokens:
        raise ValueError('原始分片超出重排序模型预算，请缩短问题')
    included={index}
    # Alternating sides prevents a preceding heading from consuming all space.
    for distance in range(1,radius+1):
        for candidate in (index+distance,index-distance):
            if not 0<=candidate<len(chunks):
                continue
            chunk=chunks[candidate]
            a,b=min(start,chunk['start_char']),max(end,chunk['end_char'])
            if reranker.pair_token_count(query,model_text(a,b))<=reranker.max_tokens:
                start,end=a,b
                included.add(candidate)
    result=dict(hit)
    result.update(text=source[start:end],start_char=start,end_char=end,
                  start_line=source.count('\n',0,start)+1,
                  end_line=source.count('\n',0,end-1)+1,
                  anchor_chunk_id=hit['chunk_id'],anchor_start_char=hit['start_char'],
                  anchor_end_char=hit['end_char'],anchor_text=hit['text'],
                  anchor_text_sha256=hit.get('text_sha256'),
                  text_sha256=hashlib.sha256(source[start:end].encode('utf-8')).hexdigest(),
                  evidence_id=f"{hit['paper_id']}:{start}-{end}",
                  evidence_kind='exact_source_window',
                  anchor_token_count=hit.get('token_count'),
                  reranker_pair_token_count=reranker.pair_token_count(query,model_text(start,end)),
                  supporting_chunk_ids=[chunks[i]['chunk_id'] for i in sorted(included)],
                  reranker_text=model_text(start,end))
    result.pop('token_count',None)
    result['anchor_embedding_text']=result.pop('embedding_text',hit['text'])
    pages=[p['page_number'] for p in document.get('page_map',[])
           if p['start_char']<end and p['end_char']>start]
    if pages:
        result.update(pdf_page_start=min(pages),pdf_page_end=max(pages))
    return result


def select_distinct_windows(hits: list[dict], top_k: int) -> list[dict]:
    """Avoid returning almost-identical overlapping windows as separate hits."""
    selected=[]
    for hit in hits:
        duplicate=False
        for other in selected:
            if hit['paper_id']!=other['paper_id']:
                continue
            overlap=max(0,min(hit['end_char'],other['end_char'])-max(hit['start_char'],other['start_char']))
            shorter=min(hit['end_char']-hit['start_char'],other['end_char']-other['start_char'])
            if shorter and overlap/shorter>=0.7:
                duplicate=True
                break
        if not duplicate:
            selected.append(hit)
        if len(selected)==top_k:
            break
    return selected
