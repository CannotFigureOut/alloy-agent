"""Small, auditable SQLite store for papers, source chunks and dense embeddings.

Vectors are little-endian float32 BLOBs. Similarity search scans the selected
model's vectors and computes exact cosine similarity; no ANN index is needed
for this small pilot. Source text is always stored as data, never executed.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any

import numpy as np


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def _identifier(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a nonempty string")
    return value


class SemanticStore:
    """One SQLite connection; use as a context manager or call ``close()``."""

    def __init__(self, path: str | Path, read_only: bool = False):
        self.path = str(path)
        self.read_only = read_only
        if read_only:
            if self.path == ":memory:":
                raise ValueError("read_only requires an existing database file")
            # as_uri percent-encodes Unicode, spaces and URI delimiters in the
            # filename. mode=ro forbids writes and cannot create a missing DB.
            path = Path(self.path).resolve()
            uri = path.as_uri() + "?mode=ro"
            self.connection = sqlite3.connect(uri, timeout=30, uri=True)
            try:
                self.connection.execute("PRAGMA schema_version").fetchone()
            except sqlite3.OperationalError as exc:
                self.connection.close()
                bundled = Path(__file__).resolve().parents[1] / "data/alloy_literature.sqlite"
                # The packaged snapshot can be read without shared-memory locks
                # on volumes that reject WAL locking. Preserve live sidecars.
                if (exc.sqlite_errorcode != sqlite3.SQLITE_PERM or path != bundled
                        or any(Path(f"{path}{suffix}").exists() for suffix in ("-wal", "-shm", "-journal"))):
                    raise
                self.connection = sqlite3.connect(uri + "&immutable=1", timeout=30, uri=True)
        else:
            if self.path != ":memory:":
                Path(self.path).parent.mkdir(parents=True, exist_ok=True)
            self.connection = sqlite3.connect(self.path, timeout=30)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.connection.execute("PRAGMA busy_timeout = 30000")
        if read_only:
            return
        with self.connection:
            self.connection.executescript("""
                CREATE TABLE IF NOT EXISTS documents (
                    paper_id TEXT PRIMARY KEY,
                    title TEXT,
                    authors_json TEXT,
                    year INTEGER,
                    doi TEXT,
                    journal TEXT,
                    language TEXT,
                    source_path TEXT,
                    archive_member TEXT,
                    original_filename TEXT,
                    metadata_evidence_json TEXT,
                    metadata_json TEXT NOT NULL,
                    source_sha256 TEXT NOT NULL,
                    markdown_text TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                CREATE TABLE IF NOT EXISTS chunks (
                    chunk_id TEXT PRIMARY KEY,
                    paper_id TEXT NOT NULL REFERENCES documents(paper_id)
                        ON DELETE CASCADE,
                    chunk_index INTEGER NOT NULL CHECK(chunk_index >= 0),
                    text TEXT NOT NULL,
                    embedding_text TEXT NOT NULL,
                    section_path_json TEXT,
                    start_char INTEGER CHECK(start_char >= 0),
                    end_char INTEGER CHECK(end_char >= start_char),
                    start_line INTEGER CHECK(start_line >= 1),
                    end_line INTEGER CHECK(end_line >= start_line),
                    token_count INTEGER CHECK(token_count >= 0),
                    text_sha256 TEXT NOT NULL,
                    metadata_json TEXT NOT NULL,
                    UNIQUE(paper_id, chunk_index)
                );
                CREATE TABLE IF NOT EXISTS embedding_models (
                    model_id TEXT PRIMARY KEY,
                    repo TEXT,
                    revision TEXT,
                    dimensions INTEGER NOT NULL CHECK(dimensions > 0),
                    max_tokens INTEGER,
                    pooling TEXT,
                    normalization TEXT,
                    model_sha256 TEXT,
                    metadata_json TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(model_id, dimensions)
                );
                CREATE TABLE IF NOT EXISTS embeddings (
                    chunk_id TEXT NOT NULL REFERENCES chunks(chunk_id)
                        ON DELETE CASCADE,
                    model_id TEXT NOT NULL,
                    dimensions INTEGER NOT NULL,
                    vector BLOB NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY(chunk_id, model_id),
                    FOREIGN KEY(model_id, dimensions)
                        REFERENCES embedding_models(model_id, dimensions),
                    CHECK(length(vector) = 4 * dimensions)
                );
                CREATE INDEX IF NOT EXISTS idx_chunks_paper
                    ON chunks(paper_id, chunk_index);
                CREATE INDEX IF NOT EXISTS idx_embeddings_model
                    ON embeddings(model_id);
            """)

    def __enter__(self) -> "SemanticStore":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def close(self) -> None:
        self.connection.close()

    def _require_document(self, paper_id: str) -> sqlite3.Row:
        row = self.connection.execute(
            "SELECT * FROM documents WHERE paper_id = ?", (paper_id,)
        ).fetchone()
        if row is None:
            raise ValueError(f"Unknown paper_id: {paper_id}")
        return row

    def _require_model(self, model_id: str) -> sqlite3.Row:
        row = self.connection.execute(
            "SELECT * FROM embedding_models WHERE model_id = ?", (model_id,)
        ).fetchone()
        if row is None:
            raise ValueError(f"Unknown model_id: {model_id}")
        return row

    def upsert_document(
        self, metadata: dict, markdown_text: str, source_sha256: str
    ) -> None:
        """Insert/update a paper; changed source invalidates its derived chunks.

        ``source_sha256`` identifies the original source bytes, which may differ
        from UTF-8 re-encoding after decoding or newline handling.
        """
        paper_id = _identifier(metadata.get("paper_id"), "paper_id")
        if not isinstance(markdown_text, str):
            raise ValueError("markdown_text must be a string")
        if (not isinstance(source_sha256, str) or len(source_sha256) != 64
                or any(c not in "0123456789abcdefABCDEF" for c in source_sha256)):
            raise ValueError("source_sha256 must be a SHA-256 hexadecimal digest")
        source_sha256 = source_sha256.lower()
        metadata_json = _json(metadata)
        fields = ["title", "year", "doi", "journal", "language", "source_path",
                  "archive_member", "original_filename"]
        values = {name: metadata.get(name) for name in fields}
        values.update(paper_id=paper_id, metadata_json=metadata_json,
                      source_sha256=source_sha256, markdown_text=markdown_text,
                      authors_json=_json(metadata.get("authors")),
                      metadata_evidence_json=_json(metadata.get("metadata_evidence")))
        with self.connection:
            old = self.connection.execute(
                "SELECT source_sha256, markdown_text FROM documents WHERE paper_id = ?",
                (paper_id,),
            ).fetchone()
            self.connection.execute("""
                INSERT INTO documents (
                    paper_id, title, authors_json, year, doi, journal, language,
                    source_path, archive_member, original_filename,
                    metadata_evidence_json, metadata_json, source_sha256, markdown_text
                ) VALUES (
                    :paper_id, :title, :authors_json, :year, :doi, :journal, :language,
                    :source_path, :archive_member, :original_filename,
                    :metadata_evidence_json, :metadata_json, :source_sha256, :markdown_text
                ) ON CONFLICT(paper_id) DO UPDATE SET
                    title=excluded.title, authors_json=excluded.authors_json,
                    year=excluded.year, doi=excluded.doi, journal=excluded.journal,
                    language=excluded.language, source_path=excluded.source_path,
                    archive_member=excluded.archive_member,
                    original_filename=excluded.original_filename,
                    metadata_evidence_json=excluded.metadata_evidence_json,
                    metadata_json=excluded.metadata_json,
                    source_sha256=excluded.source_sha256,
                    markdown_text=excluded.markdown_text,
                    updated_at=CURRENT_TIMESTAMP
            """, values)
            if old and (old["source_sha256"] != source_sha256
                        or old["markdown_text"] != markdown_text):
                self.connection.execute("DELETE FROM chunks WHERE paper_id = ?", (paper_id,))

    def put_chunks(self, paper_id: str, chunks: list[dict]) -> None:
        """Atomically replace one paper's chunks and invalidate their vectors.

        Indices must be contiguous from zero. IDs depend on paper, index and
        exact text, so repeated builds produce stable IDs without duplicates.
        """
        self._require_document(paper_id)
        rows = []
        for index, chunk in enumerate(chunks):
            chunk_index = chunk.get("chunk_index", index)
            if type(chunk_index) is not int or chunk_index != index:
                raise ValueError("chunk_index must be contiguous, ordered and zero-based")
            text = chunk.get("text")
            if not isinstance(text, str) or not text.strip():
                raise ValueError("Each chunk must have nonempty text")
            embedding_text = chunk.get("embedding_text", text)
            if not isinstance(embedding_text, str) or not embedding_text.strip():
                raise ValueError("embedding_text must be nonempty")
            offsets = {}
            for key in ("start_char", "end_char", "start_line", "end_line", "token_count"):
                val = chunk.get(key)
                minimum = 1 if key.endswith("line") else 0
                if val is not None and (type(val) is not int or val < minimum):
                    raise ValueError(f"Invalid {key}")
                offsets[key] = val
            for first, last in (("start_char", "end_char"), ("start_line", "end_line")):
                if offsets[first] is not None and offsets[last] is not None:
                    if offsets[last] < offsets[first]:
                        raise ValueError(f"{last} precedes {first}")
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            chunk_id = f"{paper_id}:{index:04d}:{digest}"
            rows.append(dict(
                chunk_id=chunk_id, paper_id=paper_id, chunk_index=index,
                text=text, embedding_text=embedding_text,
                section_path_json=_json(chunk.get("section_path")),
                text_sha256=digest, metadata_json=_json(chunk), **offsets,
            ))
        with self.connection:
            self.connection.execute("DELETE FROM chunks WHERE paper_id = ?", (paper_id,))
            self.connection.executemany("""
                INSERT INTO chunks (
                    chunk_id, paper_id, chunk_index, text, embedding_text,
                    section_path_json, start_char, end_char, start_line, end_line,
                    token_count, text_sha256, metadata_json
                ) VALUES (
                    :chunk_id, :paper_id, :chunk_index, :text, :embedding_text,
                    :section_path_json, :start_char, :end_char, :start_line, :end_line,
                    :token_count, :text_sha256, :metadata_json
                )
            """, rows)

    def register_model(self, model_metadata: dict) -> str:
        """A model_id cannot be silently reused with different model settings."""
        model_id = _identifier(model_metadata.get("model_id"), "model_id")
        dimensions = model_metadata.get("dimensions")
        if type(dimensions) is not int or dimensions < 1:
            raise ValueError("dimensions must be a positive integer")
        payload = _json(model_metadata)
        with self.connection:
            existing = self.connection.execute(
                "SELECT metadata_json FROM embedding_models WHERE model_id = ?", (model_id,)
            ).fetchone()
            if existing:
                if existing["metadata_json"] != payload:
                    raise ValueError(f"Model metadata changed for existing model_id: {model_id}")
                return model_id
            self.connection.execute("""
                INSERT INTO embedding_models (
                    model_id, repo, revision, dimensions, max_tokens, pooling,
                    normalization, model_sha256, metadata_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (model_id, model_metadata.get("repo"), model_metadata.get("revision"),
                  dimensions, model_metadata.get("max_tokens"), model_metadata.get("pooling"),
                  model_metadata.get("normalization"), model_metadata.get("model_sha256"), payload))
        return model_id

    def put_embeddings(self, paper_id: str, model_id: str, vectors: np.ndarray) -> None:
        """Store one unit-normalized vector per chunk in chunk_index order."""
        self._require_document(paper_id)
        model = self._require_model(model_id)
        chunks = self.connection.execute(
            "SELECT chunk_id FROM chunks WHERE paper_id = ? ORDER BY chunk_index", (paper_id,)
        ).fetchall()
        raw = np.asarray(vectors)
        if raw.ndim != 2 or raw.shape != (len(chunks), model["dimensions"]):
            raise ValueError(f"Expected vectors shape {(len(chunks), model['dimensions'])}, got {raw.shape}")
        if raw.dtype.kind not in "fiu":
            raise ValueError("vectors must contain real numbers")
        with np.errstate(over="ignore", invalid="ignore"):
            arr = np.asarray(raw, dtype="<f4")
        if not np.isfinite(arr).all():
            raise ValueError("vectors must contain finite float32 values")
        norms = np.linalg.norm(arr.astype(np.float64), axis=1)
        if not np.allclose(norms, 1.0, atol=1e-3, rtol=0):
            raise ValueError("Stored vectors must have unit L2 norm")
        with self.connection:
            self.connection.executemany("""
                INSERT INTO embeddings (chunk_id, model_id, dimensions, vector)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(chunk_id, model_id) DO UPDATE SET
                    dimensions=excluded.dimensions, vector=excluded.vector,
                    created_at=CURRENT_TIMESTAMP
            """, [(row["chunk_id"], model_id, model["dimensions"], arr[i].tobytes())
                  for i, row in enumerate(chunks)])

    @staticmethod
    def _chunk_record(row: sqlite3.Row) -> dict:
        result = json.loads(row["metadata_json"])
        for key in ("chunk_id", "paper_id", "chunk_index", "text", "embedding_text",
                    "start_char", "end_char", "start_line", "end_line", "token_count",
                    "text_sha256"):
            result[key] = row[key]
        result["section_path"] = json.loads(row["section_path_json"])
        return result

    def get_chunks(self, paper_id: str | None = None) -> list[dict]:
        sql = "SELECT * FROM chunks"
        params = ()
        if paper_id is not None:
            sql += " WHERE paper_id = ?"
            params = (paper_id,)
        sql += " ORDER BY paper_id, chunk_index"
        return [self._chunk_record(row) for row in self.connection.execute(sql, params)]

    def list_documents(self) -> list[dict]:
        result = []
        for row in self.connection.execute("""
            SELECT d.*, (SELECT count(*) FROM chunks c WHERE c.paper_id=d.paper_id) AS chunk_count
            FROM documents d ORDER BY d.paper_id
        """):
            item = json.loads(row["metadata_json"])
            for key in ("paper_id", "title", "year", "doi", "journal", "language", "source_path",
                        "archive_member", "original_filename", "source_sha256", "created_at",
                        "updated_at", "chunk_count"):
                item[key] = row[key]
            item["authors"] = json.loads(row["authors_json"])
            item["metadata_evidence"] = json.loads(row["metadata_evidence_json"])
            result.append(item)
        return result

    def search(
        self, query_vector: np.ndarray, model_id: str, top_k: int = 5,
        paper_id: str | None = None, language: str | None = None,
    ) -> list[dict]:
        """Return exact cosine-ranked evidence with paper and source provenance.

        ``language`` filters the document language, not the query language.
        Leave it unset to search Chinese and English papers together.
        """
        model = self._require_model(model_id)
        if type(top_k) is not int or top_k < 1:
            raise ValueError("top_k must be a positive integer")
        if language is not None and language not in ("zh", "en"):
            raise ValueError("language must be 'zh', 'en', or None")
        query = np.asarray(query_vector)
        if query.ndim != 1 or query.shape[0] != model["dimensions"]:
            raise ValueError(f"Query must have shape ({model['dimensions']},)")
        if query.dtype.kind not in "fiu":
            raise ValueError("Query must contain real numbers")
        query = query.astype(np.float64)
        if not np.isfinite(query).all():
            raise ValueError("Query must contain finite values")
        # Scale before norm calculation to avoid overflow for large valid inputs.
        max_abs = np.max(np.abs(query))
        if max_abs == 0:
            raise ValueError("Query vector must be nonzero")
        query /= max_abs
        query /= np.linalg.norm(query)
        # Rank compact vector rows first. Joining full PDF metadata to every
        # candidate duplicates page maps and opening text thousands of times.
        sql = """
            SELECT e.chunk_id, e.vector
            FROM embeddings e JOIN chunks c ON c.chunk_id=e.chunk_id
            JOIN documents d ON d.paper_id=c.paper_id
            WHERE e.model_id = ?
        """
        params = [model_id]
        if paper_id is not None:
            sql += " AND c.paper_id = ?"
            params.append(paper_id)
        if language is not None:
            sql += " AND d.language = ?"
            params.append(language)
        sql += " ORDER BY c.paper_id, c.chunk_index"
        rows = self.connection.execute(sql, params).fetchall()
        if not rows:
            return []
        matrix = np.stack([np.frombuffer(row["vector"], dtype="<f4") for row in rows]).astype(np.float64)
        norms = np.linalg.norm(matrix, axis=1)
        if not np.isfinite(matrix).all() or np.any(norms == 0):
            raise ValueError("Database contains invalid vectors")
        scores = np.clip((matrix @ query) / norms, -1.0, 1.0)
        # Stable ordering resolves equal scores deterministically by paper/index.
        order = np.argsort(-scores, kind="stable")[:top_k]
        results = []
        for index in order:
            row = self.connection.execute("""
                SELECT c.*, d.title, d.doi, d.source_path, d.archive_member,
                       d.original_filename, d.source_sha256, d.language,
                       d.metadata_json AS document_metadata_json
                FROM chunks c JOIN documents d ON d.paper_id=c.paper_id
                WHERE c.chunk_id=?
            """, (rows[int(index)]["chunk_id"],)).fetchone()
            item = self._chunk_record(row)
            for key in ("title", "doi", "source_path", "archive_member",
                        "original_filename", "source_sha256", "language"):
                item[key] = row[key]
            # Keep conversion provenance available without adding a column for
            # each new source format. The nested metadata retains all fields.
            document_metadata = json.loads(row["document_metadata_json"])
            item["document_metadata"] = document_metadata
            for key in ("original_pdf_path", "original_pdf_sha256", "pdf_sha256",
                        "page_count", "source_format", "extraction_method",
                        "page_map_path"):
                if key in document_metadata:
                    item[key] = document_metadata[key]
            item.update(score=float(scores[index]), model_id=model_id)
            results.append(item)
        return results

    def stats(self) -> dict:
        result = {}
        for key, table in (("document_count", "documents"), ("chunk_count", "chunks"),
                           ("embedding_count", "embeddings"), ("model_count", "embedding_models")):
            result[key] = self.connection.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
        result["models"] = []
        for row in self.connection.execute("""
            SELECT m.*, (SELECT count(*) FROM embeddings e WHERE e.model_id=m.model_id) AS embedding_count
            FROM embedding_models m ORDER BY m.model_id
        """):
            item = json.loads(row["metadata_json"])
            item["embedding_count"] = row["embedding_count"]
            result["models"].append(item)
        return result
