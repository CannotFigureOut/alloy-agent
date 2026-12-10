"""Bilingual filtering and evidence provenance, independent of model quality."""

import hashlib
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

from semantic_db.service import SemanticKnowledgeBase
from semantic_db.store import SemanticStore


class ServiceLanguageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "sample.sqlite"
        with SemanticStore(self.path) as store:
            store.register_model({"model_id": "test", "dimensions": 2})
            for paper_id, language, pages in (("P1", "zh", {}),
                    ("P2", "en", {"pdf_page_start": 3, "pdf_page_end": 4})):
                text = "A passage"
                store.upsert_document({"paper_id": paper_id, "title": paper_id,
                    "language": language, "authors": ["Author"], "year": 2024,
                    "quality_notes": ["Review source"],
                    "original_pdf_path": "sources/originals/P2.pdf" if pages else None},
                    text, hashlib.sha256(text.encode()).hexdigest())
                store.put_chunks(paper_id, [{"text": text, "start_line": 10,
                                            "end_line": 12, **pages}])
                store.put_embeddings(paper_id, "test", [[1.0, 0.0]])
        # The real encoder is exercised by corpus retrieval evaluation. Here,
        # deterministic vectors isolate filtering, formatting and compatibility.
        self.kb = SemanticKnowledgeBase.__new__(SemanticKnowledgeBase)
        self.kb.db_path = self.path
        self.kb.encoder = Mock()
        self.kb.encoder.metadata.return_value = {"model_id": "test"}
        self.kb.encoder.encode_query.return_value = [1.0, 0.0]

    def tearDown(self):
        self.temp.cleanup()

    def test_default_mixed_and_pdf_citation_retains_markdown_lines(self):
        response = self.kb.search("How does heat treatment affect strength?")
        self.assertIsNone(response["language_filter"])
        self.assertEqual({h["language"] for h in response["evidence"]}, {"en", "zh"})
        chinese, english = response["evidence"]
        self.assertEqual(chinese["citation"], "P1 · P1 · Markdown行10–12")
        self.assertEqual(english["citation"], "P2 · P2 · Markdown行10–12 · PDF物理页码3–4")
        self.assertEqual(english["quality_notes"], ["Review source"])
        self.assertEqual(english["original_pdf_path"], "sources/originals/P2.pdf")

    def test_language_filters_paper_not_question(self):
        response = self.kb.search("热处理如何影响强度？", language="en")
        self.assertEqual(response["language_filter"], "en")
        self.assertEqual([h["paper_id"] for h in response["evidence"]], ["P2"])
        self.kb.encoder.encode_query.assert_called_once_with("热处理如何影响强度？")
        self.assertEqual(self.kb.search("Strength?", paper_id="P1", language="en")["evidence"], [])

    def test_invalid_language_fails_before_encoding(self):
        with self.assertRaises(ValueError):
            self.kb.search("Question", language="fr")
        self.kb.encoder.encode_query.assert_not_called()

    def test_cli_language_argument_is_forwarded(self):
        import cli
        with patch("sys.argv", ["cli.py", "--db", str(self.path), "search",
                                "中文问题", "--language", "en", "--json"]), \
             patch.object(cli, "SemanticKnowledgeBase") as constructor, \
             redirect_stdout(io.StringIO()) as output:
            constructor.return_value.search.return_value = {"evidence": [], "language_filter": "en"}
            cli.main()
        constructor.return_value.search.assert_called_once_with("中文问题", 5, None, language="en")
        self.assertIn('"language_filter": "en"', output.getvalue())


if __name__ == "__main__":
    unittest.main()
