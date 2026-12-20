"""基于知识图谱的 RAG 检索与问答。

流程：用户问题 → 提取关键词 → Neo4j 全文索引 / CONTAINS 召回 Knowledge 节点
      → Cypher 展开文献、材料、性能、数值、工艺 → 拼成结构化 context
      → LLM 生成带 [来源 N] 标注的答案。
"""
from __future__ import annotations

import logging
import re
from typing import Any

try:  # 包内导入 / 顶层模块导入 双兼容
    from .config import get_driver, get_llm_client, get_settings
except ImportError:  # pragma: no cover
    from config import get_driver, get_llm_client, get_settings

logger = logging.getLogger(__name__)

STOPWORDS = {
    "的", "了", "和", "与", "在", "是", "有", "对", "为", "中", "上", "下", "及", "或", "等",
    "多少", "什么", "哪些", "如何", "怎么", "请问", "分别", "以及", "吗", "呢", "啊", "请",
    "材料", "性能", "文献", "这篇", "该", "一个", "可以", "请问", "告诉", "关于",
    "the", "of", "and", "for", "in", "on", "what", "how", "which", "is", "are", "with",
}

# 用于从连续中文串中切出有意义词组的虚词
ZH_SPLIT_RE = re.compile(r"的|和|与|在|是|有|对|为|中|上|下|及|或|等|多少|什么|哪些|如何|怎么|请问|分别|以及|吗|呢")

# Keep retrieval queries compatible with both Cypher 5 and older databases.
# Cap input rows before expanding their directly attributed entities.
FULLTEXT_CYPHER = """
CALL db.index.fulltext.queryNodes('knowledge_text', $fq)
YIELD node, score
WITH node, score LIMIT $pool
MATCH (l:Literature)-[:REPORTS]->(node)
RETURN id(node) AS knowledge_id, node.statement AS statement, node.evidence AS evidence,
       l.paper_id AS paper_id, l.title AS title, score
LIMIT $top_k
"""

KEYWORD_CYPHER = """
MATCH (l:Literature)-[:REPORTS]->(k:Knowledge)
WHERE (size($grades) = 0 OR any(grade IN $grades WHERE
    k.statement CONTAINS grade OR k.evidence CONTAINS grade OR l.title CONTAINS grade))
AND any(term IN $keywords WHERE
    toLower(k.statement) CONTAINS term OR
    toLower(k.evidence) CONTAINS term OR
    toLower(l.title) CONTAINS term)
RETURN id(k) AS knowledge_id, k.statement AS statement, k.evidence AS evidence,
       l.paper_id AS paper_id, l.title AS title
ORDER BY CASE WHEN toLower(k.statement) CONTAINS $anchor OR toLower(l.title) CONTAINS $anchor
              THEN 0 ELSE 1 END
LIMIT $top_k
"""

ENTITIES_CYPHER = """
UNWIND $ids AS knowledge_id
MATCH (k:Knowledge) WHERE id(k) = knowledge_id
MATCH (k)-[r:ABOUT_MATERIAL|HAS_PROPERTY]->(entity)
RETURN knowledge_id, type(r) AS relation, entity.name AS name
LIMIT $limit
"""


def extract_keywords(question: str, limit: int = 10) -> list[str]:
    """从自然语言问题中提取检索关键词（英文 token + 中文虚词切分）。"""
    english = re.findall(r"[A-Za-z][A-Za-z0-9-]*|\d{3,}(?:[-–][A-Za-z][A-Za-z0-9]*|[A-Za-z]*)", question)
    chinese: list[str] = []
    for segment in re.findall(r"[\u4e00-\u9fff]+", question):
        for part in ZH_SPLIT_RE.split(segment):
            part = part.strip()
            if not part or part in STOPWORDS:
                continue
            if len(part) <= 8:
                chinese.append(part)
            else:  # 超长片段按滑窗取若干 4 字词，避免漏掉长术语
                chinese.extend(part[i : i + 4] for i in range(0, min(len(part), 12), 3))

    keywords: list[str] = []
    grades = [match.group(1) for word in english
              if (match := re.fullmatch(r"(\d{3,})[-–][A-Za-z][A-Za-z0-9]*", word))]
    for word in english + grades + chinese:
        if len(word) < 2 or word.lower() in STOPWORDS or word in keywords:
            continue
        keywords.append(word)
    return keywords[:limit]


def _alloy_grades(question: str) -> list[str]:
    """只约束明确的四位铝合金牌号，避免把年份、时长和强度当作牌号。"""
    matches = re.finditer(
        r"(?<![a-z0-9.])(?:aa\s*([1-8]\d{3})(?!\d)|([1-8]\d{3})"
        r"(?=\s*(?:[-–]?\s*(?:[th]\d+|[ofw]\b)|铝|合金|alloy\b|的|$|"
        r"(?:与|和|、|/|及|vs\.?)\s*(?:aa\s*)?[1-8]\d{3})))",
        question, re.IGNORECASE,
    )
    return list(dict.fromkeys(m[1] or m[2] for m in matches))


def _lucene_query(keywords: list[str], grades: list[str] | None = None) -> str:
    escaped = [kw.replace('"', r'\"') for kw in keywords[:8]]
    terms = " OR ".join(f'"{kw}"' for kw in escaped)
    if not grades:
        return terms
    # Require a grade match before ranking by temper, process and property.
    required = " OR ".join(f'"{g}" OR "AA{g}"' for g in grades)
    # Long Chinese phrases often match publication titles. Prefer measurements
    # that mention both the requested property and the processing step.
    properties = ("屈服强度", "抗拉强度", "延伸率", "伸长率", "硬度", "疲劳寿命", "导电率")
    processes = ("时效", "固溶", "淬火", "轧制", "挤压", "焊接", "压铸", "铸造", "退火")
    for group, weight in ((properties, 5), (processes, 3)):
        for term in group:
            if any(term in kw for kw in keywords):
                terms += f' OR "{term}"^{weight}'
    return f'+({required}) ({terms})'


def _run_rows(cypher: str, params: dict[str, Any]) -> list[dict[str, Any]]:
    from neo4j import Query

    s = get_settings()
    with get_driver().session(database=s.neo4j_database) as session:
        return session.run(Query(cypher, timeout=10), **params).data()


def retrieve_context(question: str, top_k: int | None = None) -> dict[str, Any]:
    """从知识图谱召回与问题相关的子图，返回 snippets 与格式化上下文。

    Returns:
        {"question", "keywords", "snippets", "context", "method"}
        method 取值：fulltext / contains / none。
    """
    s = get_settings()
    k = top_k or s.top_k
    keywords = extract_keywords(question)
    snippets: list[dict[str, Any]] = []
    method = "none"

    if keywords:
        from neo4j.exceptions import Neo4jError

        grades = _alloy_grades(question)
        try:
            snippets = _normalize_rows(_run_rows(FULLTEXT_CYPHER, {
                "fq": _lucene_query(keywords, grades), "pool": k * 4, "top_k": k,
            }))
        except Neo4jError as exc:
            text = str(exc).lower()
            code = exc.code or ""
            if "timedout" in code.lower() or any(
                marker in text for marker in ("dbms.transaction.timeout", "transaction timed out")
            ):
                raise TimeoutError("全文检索超时") from exc
            index_unavailable = (
                code in ("Neo.ClientError.Schema.IndexNotFound", "Neo.ClientError.Procedure.ProcedureNotFound")
                or "knowledge_text" in text and any(
                    marker in text for marker in ("no such", "not found", "not online", "does not exist")
                )
            )
            unsupported_call = code in (
                "Neo.ClientError.Statement.SyntaxError", "Neo.ClientError.Statement.TypeError",
            )
            if not (index_unavailable or unsupported_call):
                raise
            logger.warning("Knowledge graph full-text retrieval failed (%s): %s",
                           code, str(exc).splitlines()[0][:300])

        if snippets:
            method = "fulltext"
        else:
            try:
                rows = _run_rows(KEYWORD_CYPHER, {
                    "keywords": [word.lower() for word in keywords],
                    "grades": grades,
                    "anchor": keywords[0].lower(),
                    "top_k": k,
                })
            except Neo4jError as exc:
                if exc.code == "Neo.ClientError.Statement.SyntaxError":
                    logger.warning("Knowledge graph keyword Cypher rejected: %s",
                                   str(exc).splitlines()[0][:300])
                raise
            snippets = _normalize_rows(rows)
            method = "contains" if snippets else "none"

        by_id = {item["knowledge_id"]: item for item in snippets if item["knowledge_id"] is not None}
        if by_id:
            try:
                entities = _run_rows(ENTITIES_CYPHER, {"ids": list(by_id), "limit": k * 24})
            except Neo4jError as exc:
                logger.warning("Knowledge graph entity enrichment unavailable (%s)", exc.code)
            else:
                for entity in entities:
                    item = by_id.get(entity["knowledge_id"])
                    name = entity.get("name")
                    if item is None or not isinstance(name, str) or not name:
                        continue
                    field = "materials" if entity["relation"] == "ABOUT_MATERIAL" else "properties"
                    if name not in item[field] and len(item[field]) < 12:
                        item[field].append(name)

    return {
        "question": question,
        "keywords": keywords,
        "snippets": snippets,
        "context": format_context(snippets),
        "method": method,
    }


def _normalize_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """规整 Neo4j 返回的行，过滤空陈述并按 score 排序。"""
    result = []
    for row in rows:
        if not row.get("statement"):
            continue
        result.append(
            {
                "knowledge_id": row.get("knowledge_id"),
                "statement": str(row["statement"])[:1200],
                "evidence": str(row.get("evidence") or "")[:1600],
                "paper_id": row.get("paper_id") or "",
                "title": row.get("title") or "",
                "materials": _unique(row.get("materials")),
                "properties": _unique(row.get("properties")),
                "values": _unique(row.get("values")),
                "processes": _unique(row.get("processes")),
                "score": float(row.get("score") or 0),
            }
        )
    result.sort(key=lambda r: r["score"], reverse=True)
    return result


def _unique(values: Any) -> list[str]:
    if not isinstance(values, list):
        return []
    seen: set[str] = set()
    out = []
    for value in values:
        if value and value not in seen:
            seen.add(value)
            out.append(str(value))
    return out


def format_context(snippets: list[dict[str, Any]]) -> str:
    """把召回的子图快照拼成带来源编号的结构化上下文。"""
    blocks = []
    for idx, item in enumerate(snippets, start=1):
        lines = [
            f"[来源 {idx}] {item['statement']}",
            f"  材料: {', '.join(item['materials']) or '未标注'} | "
            f"性能: {', '.join(item['properties']) or '未标注'} | "
            f"数值: {', '.join(item['values']) or '未标注'} | "
            f"工艺: {', '.join(item['processes']) or '未标注'}",
            f"  文献: {item['title']} (paper_id={item['paper_id']})",
        ]
        if item["evidence"]:
            lines.append(f"  原文证据: {item['evidence']}")
        blocks.append("\n".join(lines))
    return "\n\n".join(blocks)


ANSWER_SYSTEM_PROMPT = """你是材料科学文献助手，专门回答新能源汽车用铝合金等金属材料的问题。
严格依据提供的知识图谱上下文回答：
1. 每条事实后用 [来源 N] 标注出处，N 为上下文中给出的编号。
2. 不要使用上下文之外的常识补充，不要编造数值或文献。
3. 若上下文不足以回答问题，明确回答"根据当前文献库无法确定"，并说明缺少哪类信息。
4. 用简洁的中文分点作答，必要时引用具体数值、单位和工艺。"""


def _build_answer_messages(question: str, context: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": ANSWER_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"知识图谱上下文：\n{context}\n\n用户问题：{question}\n\n请给出回答。",
        },
    ]


def rag_query(question: str, top_k: int | None = None, include_context: bool = False,
              *, evidence_only: bool = False) -> dict[str, Any]:
    """基于知识图谱回答问题。

    Args:
        question: 用户自然语言问题。
        top_k: 召回知识条数，默认取配置 TOP_K。
        include_context: 返回结果中是否附带原始 context（调试用）。
        evidence_only: 仅返回本地图谱的陈述和出处，跳过外部问答模型。

    Returns:
        {"question", "answer", "sources", "keywords", "retrieved", "method", ("context")}
    """
    retrieval = retrieve_context(question, top_k=top_k)
    sources = [
        {"index": i, "title": s["title"], "paper_id": s["paper_id"]}
        for i, s in enumerate(retrieval["snippets"], start=1)
    ]

    if not retrieval["snippets"]:
        result = {
            "question": question,
            "answer": "根据当前文献库无法确定：知识图谱中没有检索到与该问题相关的知识。"
                      "请先上传相关文献并完成知识构建，或换用更具体的材料牌号 / 性能指标提问。",
            "sources": [],
            "keywords": retrieval["keywords"],
            "retrieved": 0,
            "method": retrieval["method"],
        }
    else:
        warnings = []
        answer = ""
        if not evidence_only:
            try:
                client = get_llm_client().with_options(timeout=22, max_retries=0)
                s = get_settings()
                response = client.chat.completions.create(
                    model=s.llm_model,
                    messages=_build_answer_messages(question, retrieval["context"]),
                    temperature=s.temperature,
                    max_tokens=1200,
                )
                answer = (response.choices[0].message.content or "").strip()
            except Exception:
                logger.warning("Graph answer generation failed. Returning local evidence.")
            if not answer:
                warnings.append("问答模型暂时不可用或未返回内容，已保留图谱检索证据。")
        if not answer:
            answer = "已检索到以下图谱陈述：\n" + "\n".join(
                f"- {item['statement']} [来源 {i}]"
                for i, item in enumerate(retrieval["snippets"], start=1)
            )
        result = {
            "question": question,
            "answer": answer,
            "sources": sources,
            "keywords": retrieval["keywords"],
            "retrieved": len(retrieval["snippets"]),
            "method": retrieval["method"],
            "warnings": warnings,
        }

    if include_context:
        result["context"] = retrieval["context"]
    return result


def rag_query_text(question: str, top_k: int | None = None) -> str:
    """便捷函数：只返回答案文本（含来源标注）。"""
    return rag_query(question, top_k=top_k)["answer"]


def graph_stats() -> dict[str, int]:
    """统计图谱中各类型节点与关系数量，供界面展示。"""
    cypher = """
    MATCH (n)
    WITH labels(n) AS labels
    RETURN labels[0] AS label, count(*) AS count
    ORDER BY count DESC
    """
    rows = _run_rows(cypher, {})
    return {str(row["label"]): int(row["count"]) for row in rows if row.get("label")}
