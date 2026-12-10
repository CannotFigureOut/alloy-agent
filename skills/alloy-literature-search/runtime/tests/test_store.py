"""Storage invariants tested with synthetic vectors, not model-quality claims."""

import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

import numpy as np

from semantic_db.store import SemanticStore


class SemanticStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "test.sqlite3"
        self.store = SemanticStore(self.path)
        self.model = {"model_id": "test-v1", "repo": "synthetic/unit-test",
                      "revision": "fixed", "dimensions": 3, "max_tokens": 32,
                      "pooling": "mean", "normalization": "L2", "model_sha256": "test"}
        self.store.register_model(self.model)
        self.add_paper("P1", "第一段\n第二段")
        self.add_paper("P2", "另一篇论文")
        self.chunks = [
            {"chunk_index": 0, "text": "第一段", "embedding_text": "标题：第一段",
             "section_path": ["结果"], "start_char": 0, "end_char": 3,
             "start_line": 1, "end_line": 1, "token_count": 4},
            {"chunk_index": 1, "text": "第二段", "section_path": ["结论"],
             "start_char": 4, "end_char": 7, "start_line": 2, "end_line": 2},
        ]
        self.store.put_chunks("P1", self.chunks)
        self.store.put_chunks("P2", [{"text": "另一篇论文", "start_line": 1, "end_line": 1}])
        self.store.put_embeddings("P1", "test-v1", np.array([[1, 0, 0], [0, 1, 0]]))
        self.store.put_embeddings("P2", "test-v1", np.array([[0.6, 0.8, 0]]))

    def tearDown(self):
        self.store.close()
        self.temp.cleanup()

    def add_paper(self, paper_id, text, **extra_metadata):
        metadata = {"paper_id": paper_id, "title": "标题 " + paper_id,
                    "authors": ["作者甲"], "doi": None, "language": "zh",
                    "archive_member": "文献/" + paper_id + ".md",
                    "metadata_evidence": {"title": "原文第1行"},
                    "extra_field": {"preserved": True}}
        metadata.update(extra_metadata)
        self.store.upsert_document(metadata, text, hashlib.sha256(text.encode()).hexdigest())

    def test_metadata_nulls_full_source_and_extra_fields_are_preserved(self):
        paper = self.store.list_documents()[0]
        self.assertIsNone(paper["year"])
        self.assertIsNone(paper["doi"])
        self.assertEqual(paper["authors"], ["作者甲"])
        self.assertTrue(paper["extra_field"]["preserved"])
        raw = self.store.connection.execute("SELECT markdown_text FROM documents WHERE paper_id='P1'").fetchone()
        self.assertEqual(raw[0], "第一段\n第二段")

    def test_exact_cosine_and_provenance(self):
        found = self.store.search(np.array([10, 0, 0]), "test-v1", top_k=3)
        self.assertEqual([r["paper_id"] for r in found], ["P1", "P2", "P1"])
        np.testing.assert_allclose([r["score"] for r in found], [1, 0.6, 0], atol=1e-7)
        self.assertEqual(found[0]["section_path"], ["结果"])
        self.assertEqual(found[0]["start_line"], 1)
        self.assertEqual(found[0]["archive_member"], "文献/P1.md")
        self.assertEqual(found[0]["title"], "标题 P1")

    def test_paper_filter_and_bound_parameters(self):
        result = self.store.search([1, 0, 0], "test-v1", paper_id="P2")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["paper_id"], "P2")
        self.assertEqual(self.store.search([1, 0, 0], "test-v1", paper_id="' OR 1=1 --"), [])
        self.assertEqual(self.store.stats()["document_count"], 2)

    def test_language_filter_combines_with_paper_filter_and_default_is_mixed(self):
        self.add_paper("P3", "English paper", language="en")
        self.store.put_chunks("P3", [{"text": "English paper"}])
        self.store.put_embeddings("P3", "test-v1", np.array([[0.8, 0.6, 0]]))
        mixed = self.store.search([1, 0, 0], "test-v1", top_k=4)
        self.assertEqual([r["paper_id"] for r in mixed], ["P1", "P3", "P2", "P1"])
        self.assertEqual({r["language"] for r in mixed}, {"zh", "en"})
        english = self.store.search([1, 0, 0], "test-v1", language="en")
        self.assertEqual([r["paper_id"] for r in english], ["P3"])
        self.assertEqual(len(self.store.search([1, 0, 0], "test-v1", language="zh")), 3)
        self.assertEqual(self.store.search([1, 0, 0], "test-v1", paper_id="P1", language="en"), [])
        for invalid in ("English", "", "en' OR 1=1 --"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.store.search([1, 0, 0], "test-v1", language=invalid)

    def test_pdf_source_metadata_and_physical_pages_are_returned(self):
        self.add_paper("P3", "English passage", language="en",
                       original_pdf_path="sources/originals/P3.pdf", page_count=12,
                       extraction_method="text", custom_source_field="preserved")
        self.store.put_chunks("P3", [{"text": "English passage", "start_line": 8,
                                     "end_line": 9, "pdf_page_start": 2, "pdf_page_end": 3}])
        self.store.put_embeddings("P3", "test-v1", np.array([[1, 0, 0]]))
        hit = self.store.search([1, 0, 0], "test-v1", language="en")[0]
        self.assertEqual(hit["original_pdf_path"], "sources/originals/P3.pdf")
        self.assertEqual(hit["page_count"], 12)
        self.assertEqual(hit["extraction_method"], "text")
        self.assertEqual(hit["document_metadata"]["custom_source_field"], "preserved")
        self.assertEqual((hit["pdf_page_start"], hit["pdf_page_end"]), (2, 3))
        self.assertEqual((hit["start_line"], hit["end_line"]), (8, 9))

    def test_repeat_build_is_stable_and_other_paper_is_untouched(self):
        ids = [c["chunk_id"] for c in self.store.get_chunks("P1")]
        other = self.store.get_chunks("P2")
        self.add_paper("P1", "第一段\n第二段")
        self.assertEqual(self.store.stats()["embedding_count"], 3)
        self.store.put_chunks("P1", self.chunks)
        self.assertEqual(ids, [c["chunk_id"] for c in self.store.get_chunks("P1")])
        self.assertEqual(self.store.stats()["embedding_count"], 1)
        self.assertEqual(self.store.get_chunks("P2"), other)
        self.store.put_embeddings("P1", "test-v1", np.array([[1, 0, 0], [0, 1, 0]]))
        self.store.put_embeddings("P1", "test-v1", np.array([[1, 0, 0], [0, 1, 0]]))
        self.assertEqual(self.store.stats()["chunk_count"], 3)
        self.assertEqual(self.store.stats()["embedding_count"], 3)

    def test_source_change_invalidates_only_its_derived_data(self):
        self.add_paper("P1", "已修改的文献")
        self.assertEqual(self.store.get_chunks("P1"), [])
        self.assertEqual(self.store.stats()["embedding_count"], 1)
        self.assertEqual(self.store.search([1, 0, 0], "test-v1")[0]["paper_id"], "P2")

    def test_invalid_chunks_leave_existing_chunks_and_vectors_intact(self):
        before = self.store.get_chunks("P1")
        with self.assertRaises(ValueError):
            self.store.put_chunks("P1", [{"text": "valid"}, {"text": "bad", "start_line": 0}])
        self.assertEqual(self.store.get_chunks("P1"), before)
        self.assertEqual(self.store.stats()["embedding_count"], 3)

    def test_bad_vectors_are_rejected_without_partial_updates(self):
        cases = [np.zeros((2, 2)), np.zeros((1, 3)), np.zeros((2, 3)),
                 np.array([[1, 0, 0], [np.nan, 0, 0]]),
                 np.array([[1, 0, 0], [np.inf, 0, 0]]),
                 np.array([[1, 0, 0], [2, 0, 0]]),
                 np.array([[1, 0, 0], [1j, 0, 0]])]
        for bad in cases:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.store.put_embeddings("P1", "test-v1", bad)
        self.assertEqual(self.store.stats()["embedding_count"], 3)
        self.assertEqual(self.store.search([1, 0, 0], "test-v1")[0]["text"], "第一段")

    def test_query_validation(self):
        for query in ([0, 0, 0], [1, 0], [np.nan, 1, 0], [np.inf, 0, 0], [[1, 0, 0]]):
            with self.subTest(query=query), self.assertRaises(ValueError):
                self.store.search(query, "test-v1")
        with self.assertRaises(ValueError):
            self.store.search([1, 0, 0], "test-v1", top_k=0)
        with self.assertRaises(ValueError):
            self.store.search([1, 0, 0], "unknown")

    def test_model_identity_and_dimensions_are_protected(self):
        self.assertEqual(self.store.register_model(dict(reversed(list(self.model.items())))), "test-v1")
        with self.assertRaises(ValueError):
            self.store.register_model({**self.model, "revision": "changed"})
        with self.assertRaises(ValueError):
            self.store.register_model({"model_id": "bad", "dimensions": 0})
        self.store.register_model({"model_id": "test-2d", "dimensions": 2})
        self.store.put_embeddings("P2", "test-2d", np.array([[1, 0]]))
        self.assertEqual(len(self.store.search([1, 0], "test-2d")), 1)
        self.assertEqual(len(self.store.search([1, 0, 0], "test-v1")), 3)

    def test_foreign_keys_prevent_orphans_and_cascade_deletes(self):
        with self.assertRaises(ValueError):
            self.store.put_chunks("missing", [{"text": "orphan"}])
        with self.assertRaises(sqlite3.IntegrityError):
            with self.store.connection:
                self.store.connection.execute(
                    "INSERT INTO embeddings(chunk_id,model_id,dimensions,vector) VALUES (?,?,?,?)",
                    ("missing", "test-v1", 3, np.array([1, 0, 0], dtype="<f4").tobytes()))
        with self.store.connection:
            self.store.connection.execute("DELETE FROM documents WHERE paper_id = ?", ("P1",))
        self.assertEqual(self.store.stats()["chunk_count"], 1)
        self.assertEqual(self.store.stats()["embedding_count"], 1)
        self.assertEqual(self.store.connection.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_vector_binary_format_and_reopen(self):
        row = self.store.connection.execute("SELECT vector FROM embeddings ORDER BY chunk_id LIMIT 1").fetchone()
        self.assertEqual(len(row[0]), 12)
        np.testing.assert_array_equal(np.frombuffer(row[0], dtype="<f4"), [1, 0, 0])
        with SemanticStore(self.path) as second:
            self.assertEqual(second.stats()["embedding_count"], 3)
            self.assertEqual(second.connection.execute("PRAGMA integrity_check").fetchone()[0], "ok")


if __name__ == "__main__":
    unittest.main()
