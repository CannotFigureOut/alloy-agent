"""Retrieval connections must not create or modify the source database."""

import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

from semantic_db.candidates import CandidateIndex
from semantic_db.store import SemanticStore


class ReadOnlyStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.path = self.root / "中文 文献#1.sqlite"
        self.text = "铝合金检索原文"
        self.metadata = {"paper_id": "P1", "title": "6082铝合金", "language": "zh"}
        self.digest = hashlib.sha256(self.text.encode()).hexdigest()
        with SemanticStore(self.path) as store:
            store.register_model({"model_id": "test", "dimensions": 2})
            store.upsert_document(self.metadata, self.text, self.digest)
            store.put_chunks("P1", [{"text": self.text}])
            store.put_embeddings("P1", "test", [[1.0, 0.0]])

    def tearDown(self):
        self.temp.cleanup()

    def test_existing_database_supports_reads_without_changing_bytes(self):
        before = self.path.read_bytes()
        with SemanticStore(self.path, read_only=True) as store:
            self.assertTrue(store.read_only)
            self.assertEqual(store.stats()["document_count"], 1)
            self.assertEqual(store.list_documents()[0]["title"], "6082铝合金")
            hits = store.search([1.0, 0.0], "test")
            self.assertEqual(hits[0]["text"], self.text)
            self.assertAlmostEqual(hits[0]["score"], 1.0)
            self.assertEqual(store.connection.execute("PRAGMA foreign_keys").fetchone()[0], 1)
            self.assertEqual(store.connection.execute("PRAGMA busy_timeout").fetchone()[0], 30000)
        self.assertEqual(before, self.path.read_bytes())

    def test_sqlite_rejects_api_and_direct_writes(self):
        with SemanticStore(self.path, read_only=True) as store:
            with self.assertRaises(sqlite3.OperationalError):
                store.upsert_document(self.metadata, self.text, self.digest)
            with self.assertRaises(sqlite3.OperationalError):
                store.connection.execute("DELETE FROM documents")
            with self.assertRaises(sqlite3.OperationalError):
                store.connection.execute("CREATE TABLE forbidden (id INTEGER)")
            self.assertEqual(store.stats()["document_count"], 1)

    def test_missing_database_does_not_create_file_or_parent_directory(self):
        missing = self.root / "missing-parent" / "missing.sqlite"
        with self.assertRaises(sqlite3.OperationalError):
            SemanticStore(missing, read_only=True)
        self.assertFalse(missing.exists())
        self.assertFalse(missing.parent.exists())

    def test_read_only_open_does_not_initialize_schema(self):
        empty = self.root / "empty.sqlite"
        sqlite3.connect(empty).close()
        before = empty.read_bytes()
        with SemanticStore(empty, read_only=True) as store:
            self.assertEqual(store.connection.execute(
                "SELECT name FROM sqlite_master WHERE type IN ('table', 'index')"
            ).fetchall(), [])
        self.assertEqual(before, empty.read_bytes())

    def test_read_only_memory_database_is_rejected(self):
        with self.assertRaises(ValueError):
            SemanticStore(":memory:", read_only=True)

    def test_candidate_index_reads_database_without_changing_it(self):
        before = self.path.read_bytes()
        index = CandidateIndex(self.path)
        hits = index.retrieve("6082铝合金", [1.0, 0.0], "test")
        self.assertEqual(hits[0]["paper_id"], "P1")
        self.assertEqual(before, self.path.read_bytes())


if __name__ == "__main__":
    unittest.main()
