"""Bounded, auditable candidate recall before multilingual reranking.

Cosine scores from different document languages need not be calibrated. The
lanes here therefore contribute candidates, not language-dependent score
bonuses. A downstream reranker decides which passages answer the question.
The SQLite source and its vectors are never modified.
"""

from __future__ import annotations

import math
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

from .store import SemanticStore


_FOUR_DIGIT = re.compile(r"(?<![A-Za-z0-9])(?:AA\s*[- ]?\s*)?([1-8]\d{3})(?:[-–−]?\s*T\d{1,4})?(?![A-Za-z0-9])", re.I)
_LETTER_CODE = re.compile(r"(?<![A-Za-z0-9])(?:AA\s*)?([1-8][A-Z]\d{2}|A\d{3})(?![A-Za-z0-9])", re.I)
_FORMULA = re.compile(
    r"(?<![A-Za-z0-9])Al(?:(?:Si|Mg|Mn|Cu|Zn|Fe|Sc|Zr|Ti|Cr|Ni)"
    r"(?:\d+(?:\.\d+)?)?)+(?![A-Za-z0-9])", re.I,
)
_ALLOY_CONTEXT = re.compile(r"铝|合金|(?<![A-Za-z])alloy(?![A-Za-z])|\balumini?um\b|\bAA\s*", re.I)
_MEASUREMENT_AFTER = re.compile(
    r"^\s*(?:°\s*[CF]|℃|℉|[CF]\b|rpm\b|MPa\b|GPa\b|K\b|"
    r"(?:m|mm|cm|kg|N|kN|W|kW|Hz|s|h|min)\b|年|转|摄氏|开尔文)", re.I,
)
_WORDS = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:[-–][A-Za-z0-9]+)*")
_STOP_WORDS = frozenset("a an and are as at be been by can did do does during for from had has have how in into is it its may of on or than that the their these this those to under using was were what when where which why with would highest lowest effect effects study influence investigation properties property alloy alloys aluminum aluminium material materials".split())


def alloy_codes(text: str, known_codes: set[str] | None = None) -> set[str]:
    """Recognize explicit alloy designations, preserving 6063 versus 6061.

    Bare four-digit numbers require alloy context or a designation already
    found in document titles. Explicit calendar years and measured quantities
    are excluded; 2024 and 2050 remain valid when identified as alloys.
    ASCII boundaries allow forms such as ``6082铝合金``.
    Temper suffixes (T6, T651, etc.) are intentionally not part of an alloy ID.
    """
    text = str(text)
    codes = {m.group(1).upper() for m in _LETTER_CODE.finditer(text)}
    codes.update(m.group(0).upper() for m in _FORMULA.finditer(text))
    for match in _FOUR_DIGIT.finditer(text):
        code = match.group(1)
        if _MEASUREMENT_AFTER.match(text[match.end():match.end() + 20]):
            continue
        explicit = match.group(0).upper().lstrip().startswith("AA")
        nearby = text[max(0, match.start() - 18):match.end() + 18]
        if 1900 <= int(code) <= 2099 and not explicit:
            # 2xxx alloys overlap calendar years. A nearby mention elsewhere
            # of aluminum does not turn "in 2024" into an alloy designation.
            before = text[max(0, match.start() - 24):match.start()]
            after = text[match.end():match.end() + 24]
            direct_alloy = (re.match(r"^\s*(?:铝合金|合金|alloy(?![A-Za-z])|alumini?um\s+alloy(?![A-Za-z]))", after, re.I)
                            or re.search(r"(?:铝合金|合金|alloy)\s*$", before, re.I))
            if not direct_alloy:
                continue
        if explicit or (known_codes is not None and code in known_codes) or _ALLOY_CONTEXT.search(nearby):
            codes.add(code)
    return codes


def _terms(text: str) -> set[str]:
    return {term for word in _WORDS.findall(text.lower())
            for term in word.replace("–", "-").split("-")
            if len(term) >= 3 and term not in _STOP_WORDS and not term.isdigit()}


class CandidateIndex:
    """Snapshot of documents, exact chunks and model vectors loaded once.

    ``documents`` and ``texts`` are keyed by paper ID. ``by_paper`` contains
    chunks in source order. Recreate this index after rebuilding the database.
    Defaults bound each retrieval to 80 candidates, with a hard cap of 120.
    ``top_k`` is the candidate budget, not the final number of displayed hits.
    """

    MAX_CANDIDATES = 120
    MIXED_LANE = 30
    LANGUAGE_LANE = 30
    MAX_ANCHOR_DOCUMENTS = 5
    SMALL_ANCHOR_DOCUMENT = 40
    CHUNKS_PER_ANCHOR = 8
    KEYWORD_LANE = 12

    def __init__(self, db_path: str | Path):
        if str(db_path) != ":memory:" and not Path(db_path).is_file():
            raise FileNotFoundError(db_path)
        with SemanticStore(db_path, read_only=True) as store:
            self.documents = {doc["paper_id"]: doc for doc in store.list_documents()}
            self.texts = {row["paper_id"]: row["markdown_text"] for row in
                          store.connection.execute("SELECT paper_id, markdown_text FROM documents")}
            self.chunks = store.get_chunks()
            model_metadata = store.stats()["models"]
            vector_rows = list(store.connection.execute(
                "SELECT chunk_id, model_id, dimensions, vector FROM embeddings "
                "ORDER BY model_id, chunk_id"))
        self.by_paper: dict[str, list[dict]] = defaultdict(list)
        self.chunk_by_id = {chunk["chunk_id"]: chunk for chunk in self.chunks}
        for chunk in self.chunks:
            self.by_paper[chunk["paper_id"]].append(chunk)
        self.models = {model["model_id"]: model for model in model_metadata}
        grouped = defaultdict(list)
        for row in vector_rows:
            grouped[row["model_id"]].append(row)
        self._vectors = {}
        self._positions = {}
        self._rows = {}
        for model_id, rows in grouped.items():
            dimensions = self.models[model_id]["dimensions"]
            matrix = np.stack([np.frombuffer(row["vector"], dtype="<f4") for row in rows])
            if matrix.shape != (len(rows), dimensions) or not np.isfinite(matrix).all():
                raise ValueError("Database contains invalid vectors")
            norms = np.linalg.norm(matrix.astype(np.float64), axis=1)
            if np.any(norms == 0):
                raise ValueError("Database contains zero vectors")
            self._vectors[model_id] = matrix / norms.astype(np.float32)[:, None]
            self._rows[model_id] = [self.chunk_by_id[row["chunk_id"]] for row in rows]
            self._positions[model_id] = {row["chunk_id"]: i for i, row in enumerate(rows)}
        self._title_codes = {pid: alloy_codes(doc.get("title") or "")
                             for pid, doc in self.documents.items()}
        self._known_codes = set().union(*self._title_codes.values()) if self._title_codes else set()
        self._title_terms = {pid: _terms(doc.get("title") or "")
                             for pid, doc in self.documents.items()}
        self._lower_texts = [chunk["text"].lower() for chunk in self.chunks]
        self._chunk_global_position = {chunk["chunk_id"]: i for i, chunk in enumerate(self.chunks)}

    def _record(self, chunk: dict, score: float, model_id: str, sources: list[str]) -> dict:
        item = dict(chunk)
        doc = self.documents[chunk["paper_id"]]
        for key in ("title", "doi", "source_path", "archive_member", "original_filename",
                    "source_sha256", "language", "original_pdf_path", "original_pdf_sha256",
                    "pdf_sha256", "page_count", "source_format", "extraction_method", "page_map_path"):
            if key in doc:
                item[key] = doc[key]
        item.update(document_metadata=doc, model_id=model_id, score=score,
                    embedding_score=score, recall_sources=list(sources))
        return item

    def retrieve(self, query: str, query_vector: np.ndarray, model_id: str,
                 top_k: int = 80, paper_id: str | None = None,
                 language: str | None = None) -> list[dict]:
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be a nonempty string")
        if type(top_k) is not int or top_k < 1:
            raise ValueError("top_k must be a positive integer")
        if language is not None and language not in ("zh", "en"):
            raise ValueError("language must be 'zh', 'en', or None")
        if model_id not in self.models:
            raise ValueError(f"Unknown model_id: {model_id}")
        raw = np.asarray(query_vector)
        dimensions = self.models[model_id]["dimensions"]
        if raw.ndim != 1 or raw.shape[0] != dimensions or raw.dtype.kind not in "fiu":
            raise ValueError(f"Query must contain real numbers with shape ({dimensions},)")
        query_arr = raw.astype(np.float64)
        if not np.isfinite(query_arr).all() or not np.any(query_arr):
            raise ValueError("Query must contain finite, nonzero values")
        query_arr /= np.max(np.abs(query_arr))
        query_arr /= np.linalg.norm(query_arr)
        if model_id not in self._vectors:
            return []
        rows = self._rows[model_id]
        scores = np.clip(self._vectors[model_id] @ query_arr.astype(np.float32), -1, 1)
        eligible = [i for i, row in enumerate(rows)
                    if (paper_id is None or row["paper_id"] == paper_id)
                    and (language is None or self.documents[row["paper_id"]].get("language") == language)]
        if not eligible:
            return []
        order = sorted(eligible, key=lambda i: (-float(scores[i]), rows[i]["paper_id"], rows[i]["chunk_index"]))
        budget = min(top_k, self.MAX_CANDIDATES)
        selected: dict[int, list[str]] = {}

        def add(index: int, source: str) -> None:
            if index in selected:
                if source not in selected[index]:
                    selected[index].append(source)
            elif len(selected) < budget:
                selected[index] = [source]

        codes = alloy_codes(query, self._known_codes)
        terms = _terms(query)
        eligible_papers = {rows[i]["paper_id"] for i in eligible}
        anchored = [pid for pid in eligible_papers if codes & self._title_codes[pid]]
        paper_best = {}
        for i in order:
            paper_best.setdefault(rows[i]["paper_id"], float(scores[i]))
        anchored.sort(key=lambda pid: (-len(codes & self._title_codes[pid]),
                                     -len(terms & self._title_terms[pid]), -paper_best[pid], pid))
        # A small explicitly named alloy document can contribute every chunk.
        # Reserve this lane before admitting raw-cosine candidates; its bounded
        # budget still leaves capacity for every language and the mixed lane.
        # Favor a complete small paper over spending that budget on several
        # long papers' highly repetitive title-adjacent fragments.
        anchor_rows = {pid: [i for i in order if rows[i]["paper_id"] == pid]
                       for pid in anchored[:self.MAX_ANCHOR_DOCUMENTS]}
        anchor_budget = min(56, max(1, int(budget * .7)))
        anchor_order = sorted(anchor_rows, key=lambda pid: (len(anchor_rows[pid]) > self.SMALL_ANCHOR_DOCUMENT,
                                                          anchored.index(pid)))
        for pid in anchor_order:
            per_paper = anchor_rows[pid]
            count = (len(per_paper) if len(per_paper) <= self.SMALL_ANCHOR_DOCUMENT
                     else self.CHUNKS_PER_ANCHOR)
            for index in per_paper[:count]:
                if len(selected) >= anchor_budget:
                    break
                add(index, "alloy_title")

        lanes = [("mixed", order[:self.MIXED_LANE])]
        for lang in sorted({self.documents[rows[i]["paper_id"]].get("language") or "unknown" for i in eligible}):
            lanes.append((f"language:{lang}", [i for i in order
                          if (self.documents[rows[i]["paper_id"]].get("language") or "unknown") == lang][:self.LANGUAGE_LANE]))

        # Literal technical terms add a lexical route when dense retrieval
        # misses a specific material or process. Terms never change cosine.
        if terms:
            lexical = defaultdict(float)
            for term in terms:
                pattern = re.compile(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])")
                matches = [i for i in eligible if pattern.search(self._lower_texts[
                    self._chunk_global_position[rows[i]["chunk_id"]]])]
                if not matches:
                    continue
                weight = math.log(1 + len(eligible) / len(matches))
                for index in matches:
                    lexical[index] += weight
            lexical_order = sorted(lexical, key=lambda i: (-lexical[i], -float(scores[i]),
                                                          rows[i]["paper_id"], rows[i]["chunk_index"]))
            lanes.append(("literal_terms", lexical_order[:self.KEYWORD_LANE]))
        # Round-robin admission preserves each recall route when the union is
        # larger than the candidate budget. No language score adjustment.
        for rank in range(max((len(lane) for _, lane in lanes), default=0)):
            for name, lane in lanes:
                if rank < len(lane):
                    add(lane[rank], name)
        return [self._record(rows[index], float(scores[index]), model_id, sources)
                for index, sources in selected.items()]
