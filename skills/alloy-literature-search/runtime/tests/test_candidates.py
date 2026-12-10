"""Recall invariants with synthetic vectors, not model-quality claims."""

import hashlib
import tempfile
import unittest
from pathlib import Path

import numpy as np

from semantic_db.candidates import CandidateIndex, alloy_codes
from semantic_db.store import SemanticStore


class AlloyCodesTests(unittest.TestCase):
    def test_designations_and_chinese_boundaries(self):
        self.assertEqual(alloy_codes("AA6063-T6铝板，6082合金、7N01、A356与AlSi10MnMg"),
                         {"6063", "6082", "7N01", "A356", "ALSI10MNMG"})
        self.assertEqual(alloy_codes("aa 6063–T6 aluminum alloy"), {"6063"})
        self.assertEqual(alloy_codes("AA6063T6 plate"), {"6063"})

    def test_years_and_measurements_are_not_alloy_designations(self):
        self.assertEqual(alloy_codes("2022年铝合金研究，3000 rpm，6063 °C，3500转，2026 study"), set())
        self.assertEqual(alloy_codes("What happened in 6063?"), set())
        self.assertEqual(alloy_codes("6082 properties", {"6082"}), {"6082"})

    def test_2xxx_alloys_are_not_rejected_as_calendar_years(self):
        self.assertEqual(alloy_codes("2024铝合金与2050 alloy的热处理，AA2024-T3"), {"2024", "2050"})
        self.assertEqual(alloy_codes("2024年铝合金研究，in 2050 aluminum research", {"2024", "2050"}), set())
        self.assertEqual(alloy_codes("2024年研究，in 2050, study aluminum", {"2024", "2050"}), set())

    def test_exact_codes_do_not_merge_alloys_or_substrings(self):
        self.assertEqual(alloy_codes("6061 alloy"), {"6061"})
        self.assertNotIn("6063", alloy_codes("AA6061-T6 alloy"))
        self.assertEqual(alloy_codes("XAA6063 foo6063 16063"), set())


class CandidateIndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "recall.sqlite"
        self.store = SemanticStore(self.path)
        self.model_id = "synthetic"
        self.store.register_model({"model_id": self.model_id, "dimensions": 3})
        self.add_paper("ZH", "6061铝合金连接性能", "zh", 60, [1, 0, 0])
        self.add_paper("EN", "Friction stir welding of AA6063-T6 aluminum alloy", "en", 35, [0, 1, 0])
        self.add_paper("OTHER", "Another English topic", "en", 40, [.6, .8, 0])
        self.store.close()
        self.index = CandidateIndex(self.path)

    def tearDown(self):
        self.temp.cleanup()

    def add_paper(self, paper_id, title, language, count, vector):
        texts = [f"{paper_id} passage {i} " + ("needleword" if i == count - 1 else "general text")
                 for i in range(count)]
        text = "\n".join(texts)
        metadata = {"paper_id": paper_id, "title": title, "language": language,
                    "doi": "10.example/" + paper_id, "source_path": paper_id + ".md",
                    "original_pdf_path": paper_id + ".pdf", "page_count": 10,
                    "quality_notes": ["source note"]}
        self.store.upsert_document(metadata, text, hashlib.sha256(text.encode()).hexdigest())
        chunks = []
        cursor = 0
        for i, part in enumerate(texts):
            chunks.append({"text": part, "start_char": cursor, "end_char": cursor + len(part),
                           "start_line": i + 1, "end_line": i + 1,
                           "pdf_page_start": 1, "pdf_page_end": 1, "section_path": ["Results"]})
            cursor += len(part) + 1
        self.store.put_chunks(paper_id, chunks)
        v = np.asarray(vector, dtype=np.float32)
        v /= np.linalg.norm(v)
        self.store.put_embeddings(paper_id, self.model_id, np.tile(v, (count, 1)))

    def test_per_language_lane_recovers_candidates_despite_score_bias(self):
        found = self.index.retrieve("连接性能问题", [1, 0, 0], self.model_id, top_k=80)
        english = [hit for hit in found if hit["language"] == "en"]
        self.assertGreaterEqual(len(english), 20)
        self.assertTrue(any("language:en" in hit["recall_sources"] for hit in english))
        self.assertTrue(all(hit["embedding_score"] == hit["score"] for hit in found))

    def test_unique_small_alloy_document_retains_all_chunks(self):
        found = self.index.retrieve("AA6063-T6铝板最佳焊接参数", [1, 0, 0], self.model_id)
        anchored = [hit for hit in found if "alloy_title" in hit["recall_sources"]]
        self.assertEqual(len(anchored), 35)
        self.assertEqual({hit["paper_id"] for hit in anchored}, {"EN"})
        self.assertIn(34, {hit["chunk_index"] for hit in anchored})
        self.assertLessEqual(len(found), 80)

    def test_precise_code_excludes_other_alloy_from_anchor_lane(self):
        found = self.index.retrieve("6082铝合金", [1, 0, 0], self.model_id)
        self.assertFalse(any("alloy_title" in item["recall_sources"] for item in found))
        found = self.index.retrieve("6061铝合金", [1, 0, 0], self.model_id)
        self.assertEqual({hit["paper_id"] for hit in found if "alloy_title" in hit["recall_sources"]}, {"ZH"})
        self.assertEqual(sum("alloy_title" in hit["recall_sources"] for hit in found), 8)

    def test_small_anchor_is_complete_even_when_other_long_papers_share_code(self):
        self.store = SemanticStore(self.path)
        self.add_paper("LONG", "6063铝合金研究", "zh", 100, [1, 0, 0])
        self.store.close()
        index = CandidateIndex(self.path)
        found = index.retrieve("6063铝合金焊接", [1, 0, 0], self.model_id, top_k=80)
        self.assertEqual(sum(hit["paper_id"] == "EN" and "alloy_title" in hit["recall_sources"]
                             for hit in found), 35)
        self.assertEqual(sum(hit["paper_id"] == "LONG" and "alloy_title" in hit["recall_sources"]
                             for hit in found), 8)
        self.assertTrue(any("language:zh" in hit["recall_sources"] for hit in found))

    def test_filters_apply_to_every_recall_lane(self):
        en = self.index.retrieve("6061合金 needleword", [1, 0, 0], self.model_id, language="en")
        self.assertTrue(en)
        self.assertEqual({hit["language"] for hit in en}, {"en"})
        paper = self.index.retrieve("6063 needleword", [1, 0, 0], self.model_id, paper_id="OTHER")
        self.assertEqual({hit["paper_id"] for hit in paper}, {"OTHER"})
        self.assertEqual(self.index.retrieve("6063", [1, 0, 0], self.model_id,
                                             paper_id="EN", language="zh"), [])

    def test_literal_terms_and_source_provenance(self):
        found = self.index.retrieve("needleword", [1, 0, 0], self.model_id)
        literal = [hit for hit in found if "literal_terms" in hit["recall_sources"]]
        self.assertEqual({hit["chunk_index"] for hit in literal}, {34, 39, 59})
        item = literal[0]
        paper_id = item["paper_id"]
        self.assertEqual(item["text"], self.index.texts[paper_id][item["start_char"]:item["end_char"]])
        self.assertEqual(item["original_pdf_path"], paper_id + ".pdf")
        self.assertEqual(item["document_metadata"]["quality_notes"], ["source note"])
        self.assertEqual(item["pdf_page_start"], 1)

    def test_budget_hard_cap_and_snapshot_does_not_change_database(self):
        before = hashlib.sha256(self.path.read_bytes()).hexdigest()
        found = self.index.retrieve("needleword", [1, 0, 0], self.model_id, top_k=500)
        self.assertLessEqual(len(found), CandidateIndex.MAX_CANDIDATES)
        self.assertEqual(len({hit["chunk_id"] for hit in found}), len(found))
        self.assertEqual(len(self.index.retrieve("6063合金", [1, 0, 0], self.model_id, top_k=5)), 5)
        self.assertEqual(hashlib.sha256(self.path.read_bytes()).hexdigest(), before)

    def test_validation_and_stable_ranking(self):
        for query, vector, model, kwargs in [
            ("", [1, 0, 0], self.model_id, {}),
            ("q", [1, 0], self.model_id, {}),
            ("q", [0, 0, 0], self.model_id, {}),
            ("q", [np.nan, 0, 0], self.model_id, {}),
            ("q", [1, 0, 0], "unknown", {}),
            ("q", [1, 0, 0], self.model_id, {"top_k": 0}),
            ("q", [1, 0, 0], self.model_id, {"language": "xx"}),
        ]:
            with self.subTest(query=query, kwargs=kwargs), self.assertRaises(ValueError):
                self.index.retrieve(query, vector, model, **kwargs)
        first = self.index.retrieve("连接参数", [1e300, 0, 0], self.model_id)
        second = self.index.retrieve("连接参数", [1, 0, 0], self.model_id)
        self.assertEqual([hit["chunk_id"] for hit in first], [hit["chunk_id"] for hit in second])


if __name__ == "__main__":
    unittest.main()
