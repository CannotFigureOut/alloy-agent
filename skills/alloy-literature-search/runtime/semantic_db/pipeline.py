"""Build, audit and export a multilingual literature semantic database."""
from __future__ import annotations

import hashlib
import json
import os
import platform
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import numpy as np

from .chunking import chunk_markdown, make_raw_embedding_text
from .encoder import E5Encoder, ROOT
from .minilm_encoder import MiniLMEncoder
from .model import DEFAULT_MODEL_DIR, load_encoder
from .service import DEFAULT_DB, SemanticKnowledgeBase
from .store import SemanticStore


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def attach_pdf_pages(chunks: list[dict], paper: dict, text_length: int) -> None:
    """Attach physical PDF pages from the exact Markdown extraction map."""
    page_map = paper.get("page_map")
    if not page_map:
        return
    cursor = 0
    for number, page in enumerate(page_map, 1):
        if (page["page_number"] != number or page["start_char"] != cursor or
                page["end_char"] <= cursor):
            raise ValueError(f"Invalid PDF page map: {paper['paper_id']}")
        cursor = page["end_char"]
    if cursor != text_length or len(page_map) != paper["page_count"]:
        raise ValueError(f"Incomplete PDF page map: {paper['paper_id']}")
    for chunk in chunks:
        pages = [p["page_number"] for p in page_map
                 if p["start_char"] < chunk["end_char"] and p["end_char"] > chunk["start_char"]]
        if not pages:
            raise ValueError(f"Chunk without PDF provenance: {paper['paper_id']}")
        chunk.update(pdf_page_start=min(pages), pdf_page_end=max(pages))


def validate_store(store: SemanticStore, encoder: E5Encoder | MiniLMEncoder | None = None,
                   source_root: Path | None = ROOT) -> dict:
    """Audit all stored chunks/vectors, not only a sample."""
    errors = []
    integrity = store.connection.execute("PRAGMA integrity_check").fetchone()[0]
    foreign_keys = store.connection.execute("PRAGMA foreign_key_check").fetchall()
    if integrity != "ok" or foreign_keys:
        errors.append("SQLite integrity or foreign key check failed")
    stats = store.stats()
    if not stats["document_count"] or not stats["chunk_count"]:
        errors.append("Database is empty")
    if stats["chunk_count"] != stats["embedding_count"] or stats["model_count"] != 1:
        errors.append("Expected one model and one vector per chunk")
    model = stats["models"][0] if stats["models"] else {}
    prefix = model.get("passage_prefix", "")
    token_budget = min(384, model.get("max_tokens") or 384)
    if encoder:
        stored_metadata = {key: value for key, value in model.items() if key != "embedding_count"}
        if stored_metadata != encoder.metadata():
            errors.append("Validation encoder does not match database model metadata")
    papers = []
    max_tokens = 0
    for document in store.list_documents():
        paper_id = document["paper_id"]
        text = store.connection.execute("SELECT markdown_text FROM documents WHERE paper_id=?", (paper_id,)).fetchone()[0]
        chunks = store.get_chunks(paper_id)
        expected_pages = [dict(chunk) for chunk in chunks]
        attach_pdf_pages(expected_pages, document, len(text))
        for chunk, expected in zip(chunks, expected_pages):
            if (chunk.get("pdf_page_start"), chunk.get("pdf_page_end")) != (expected.get("pdf_page_start"), expected.get("pdf_page_end")):
                errors.append(f"{chunk['chunk_id']}: PDF page mapping mismatch")
        covered = bytearray(len(text))
        for chunk in chunks:
            start, end = chunk["start_char"], chunk["end_char"]
            if not (0 <= start < end <= len(text)) or text[start:end] != chunk["text"]:
                errors.append(f"{chunk['chunk_id']}: source span mismatch")
                continue
            covered[start:end] = b"\x01" * (end - start)
            if chunk["start_line"] != text.count("\n", 0, start) + 1 or chunk["end_line"] != text.count("\n", 0, end - 1) + 1:
                errors.append(f"{chunk['chunk_id']}: source line mismatch")
            if hashlib.sha256(chunk["text"].encode("utf-8")).hexdigest() != chunk["text_sha256"]:
                errors.append(f"{chunk['chunk_id']}: text hash mismatch")
            if not chunk["embedding_text"].startswith(prefix) or not chunk["embedding_text"].endswith(chunk["text"]):
                errors.append(f"{chunk['chunk_id']}: passage prefix/content mismatch")
            if encoder and encoder.token_count(chunk["embedding_text"]) != chunk["token_count"]:
                errors.append(f"{chunk['chunk_id']}: token count mismatch")
            max_tokens = max(max_tokens, chunk["token_count"])
        missed = sum(1 for i, character in enumerate(text) if not character.isspace() and not covered[i])
        if missed:
            errors.append(f"{paper_id}: {missed} non-whitespace characters missing")
        source_status = "not_available"
        pdf_status = "not_applicable"
        if source_root is not None:
            path = source_root / document["source_path"]
            if path.is_file():
                raw = path.read_bytes()
                valid = (hashlib.sha256(raw).hexdigest() == document["source_sha256"] and path.read_text(encoding="utf-8") == text)
                source_status = "matched" if valid else "mismatch"
                if not valid:
                    errors.append(f"{paper_id}: source file mismatch")
            else:
                errors.append(f"{paper_id}: source file missing")
            if document.get("original_pdf_path"):
                pdf = source_root / document["original_pdf_path"]
                valid_pdf = pdf.is_file() and hashlib.sha256(pdf.read_bytes()).hexdigest() == document["original_pdf_sha256"]
                pdf_status = "matched" if valid_pdf else "missing_or_mismatch"
                if not valid_pdf:
                    errors.append(f"{paper_id}: original PDF hash mismatch or file missing")
        papers.append({"paper_id": paper_id, "title": document["title"], "chunk_count": len(chunks),
                       "language": document.get("language"), "source_file": source_status,
                       "original_pdf": pdf_status, "pdf_pages": document.get("page_count"),
                       "uncovered_nonwhitespace_characters": missed})
    norm_errors = []
    for row in store.connection.execute("SELECT chunk_id, dimensions, vector FROM embeddings"):
        vector = np.frombuffer(row["vector"], dtype="<f4")
        if len(vector) != row["dimensions"] or not np.isfinite(vector).all():
            errors.append(f"{row['chunk_id']}: invalid vector")
        else:
            delta = abs(float(np.linalg.norm(vector.astype(np.float64))) - 1.0)
            norm_errors.append(delta)
            if delta > 1e-3:
                errors.append(f"{row['chunk_id']}: non-unit vector")
    if max_tokens > token_budget:
        errors.append(f"Chunk exceeds configured {token_budget} token budget")
    return {"passed": not errors, "errors": errors, "sqlite_integrity": integrity,
            "foreign_key_violations": len(foreign_keys), "stats": stats, "papers": papers,
            "documents_by_language": dict(Counter(p["language"] for p in papers)),
            "max_chunk_tokens": max_tokens, "token_counts_rechecked_with_model": encoder is not None,
            "max_vector_norm_error": max(norm_errors, default=None)}


def build_database(db_path: Path = DEFAULT_DB, manifest_path: Path = ROOT / "selected_papers.json",
                   model_dir: Path = DEFAULT_MODEL_DIR, rebuild: bool = False) -> dict:
    if db_path.exists() and not rebuild:
        raise FileExistsError("数据库已存在。查看用 stats/search；确认重新构建时加 --rebuild。")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    papers = manifest["papers"]
    if not papers or len({p["paper_id"] for p in papers}) != len(papers):
        raise ValueError("文献清单为空或paper_id重复")
    encoder = load_encoder(model_dir)
    if isinstance(encoder, MiniLMEncoder):
        chunk_settings = {"max_tokens": 128, "overlap_tokens": 16,
                          "format_embedding": make_raw_embedding_text}
        format_name = "raw source text; title and section stored as metadata"
    else:
        chunk_settings = {"max_tokens": 384, "overlap_tokens": 40}
        format_name = "E5 passage prefix with title and section context"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    staging = db_path.with_name(f".{db_path.name}.{uuid4().hex}.building")
    with SemanticStore(staging) as store:
        model_id = store.register_model(encoder.metadata())
        for index, paper in enumerate(papers, 1):
            source = manifest_path.parent / paper["source_path"]
            raw = source.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            if digest != paper["source_sha256"]:
                raise ValueError(f"原文与清单哈希不一致: {source}")
            text = source.read_text(encoding="utf-8")
            chunks = chunk_markdown(text, encoder.token_count, title=paper["title"],
                                    **chunk_settings)
            if not chunks:
                raise ValueError(f"文献为空: {source}")
            attach_pdf_pages(chunks, paper, len(text))
            print(f"[{index}/{len(papers)}] {paper['paper_id']}: {len(chunks)} chunks, encoding...", flush=True)
            store.upsert_document(paper, text, digest)
            store.put_chunks(paper["paper_id"], chunks)
            vectors = encoder.encode([chunk["embedding_text"] for chunk in chunks])
            store.put_embeddings(paper["paper_id"], model_id, vectors)
        report = validate_store(store, encoder, manifest_path.parent)
        if not report["passed"]:
            raise ValueError(f"数据库验证失败，保留临时数据库供检查: {staging}\n{report['errors']}")
    os.replace(staging, db_path)
    report.update(built_at_utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                  database=str(db_path), archive_source=manifest.get("archive_source"),
                  archive_sources=manifest.get("archive_sources", [manifest.get("archive_source")]),
                  manifest_sha256=hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
                  chunking={"max_tokens": chunk_settings["max_tokens"],
                            "long_block_overlap_tokens": chunk_settings["overlap_tokens"],
                            "embedding_format": format_name,
                            "module_sha256": hashlib.sha256((ROOT / "semantic_db" / "chunking.py").read_bytes()).hexdigest()},
                  model_assets=encoder.assets)
    write_json(ROOT / "reports" / "build_validation.json", report)
    export_database(db_path)
    return report


def export_database(db_path: Path = DEFAULT_DB) -> dict:
    """Readable metadata/chunks plus interoperable ordered float32 NPY vectors."""
    if not db_path.is_file():
        raise FileNotFoundError(db_path)
    output = db_path.parent / "exports"
    output.mkdir(parents=True, exist_ok=True)
    with SemanticStore(db_path) as store:
        write_json(output / "documents.json", store.list_documents())
        write_json(output / "models.json", store.stats()["models"])
        chunks = store.get_chunks()
        with (output / "chunks.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
            for chunk in chunks:
                handle.write(json.dumps(chunk, ensure_ascii=False, allow_nan=False) + "\n")
        models = store.stats()["models"]
        if len(models) != 1:
            raise ValueError("Export currently requires exactly one model")
        rows = store.connection.execute("""SELECT e.chunk_id, e.vector FROM embeddings e
            JOIN chunks c ON c.chunk_id=e.chunk_id WHERE e.model_id=? ORDER BY c.paper_id,c.chunk_index""",
            (models[0]["model_id"],)).fetchall()
        np.save(output / "vectors.npy", np.stack([np.frombuffer(row["vector"], dtype="<f4") for row in rows]), allow_pickle=False)
        write_json(output / "vector_chunk_ids.json", [row["chunk_id"] for row in rows])
    return {"directory": str(output), "chunks": len(chunks), "vectors": len(rows)}


def evaluate_retrieval(db_path: Path = DEFAULT_DB, model_dir: Path = DEFAULT_MODEL_DIR,
                       cases_path: Path = ROOT / "reports" / "retrieval_cases.json",
                       retrieval_mode: str = 'rerank') -> dict:
    kb = SemanticKnowledgeBase(db_path, model_dir,retrieval_mode=retrieval_mode)
    cases = json.loads(cases_path.read_text(encoding="utf-8"))
    results = []
    for case in cases:
        response = kb.search(case["query"], top_k=5)
        hits = response["evidence"]
        result = dict(case)
        result["document_hit_at_1"] = bool(hits and hits[0]["paper_id"] == case["expected_paper_id"])
        result["document_hit_at_3"] = any(h["paper_id"] == case["expected_paper_id"] for h in hits[:3])
        result["expected_phrase_hit_at_5"] = any(h["paper_id"] == case["expected_paper_id"] and case["expected_phrase"] in h["text"] for h in hits)
        result["hits"] = [{key: h.get(key) for key in ("chunk_id", "paper_id", "score", "score_type", "embedding_score", "rerank_score", "start_line", "end_line", "text")} for h in hits]
        results.append(result)
    report = {"evaluated_at_utc": datetime.now(timezone.utc).isoformat(), "case_count": len(cases),
              "document_hits_at_1": sum(r["document_hit_at_1"] for r in results),
              "document_hits_at_3": sum(r["document_hit_at_3"] for r in results),
              "expected_phrase_hits_at_5": sum(r["expected_phrase_hit_at_5"] for r in results),
              'retrieval':response['retrieval'],
              "scope": f"{len(cases)}个人工构造的冒烟检索问题，不代表独立测试集性能，也不评价LLM答案正确率。",
              "cases": results}
    write_json(ROOT / "reports" / "retrieval_evaluation.json", report)
    return report
