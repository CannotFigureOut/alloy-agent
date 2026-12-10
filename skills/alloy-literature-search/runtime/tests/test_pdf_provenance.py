import unittest

from semantic_db.pipeline import attach_pdf_pages


class PDFProvenanceTests(unittest.TestCase):
    def setUp(self):
        self.paper = {"paper_id": "P006", "page_count": 2, "page_map": [
            {"page_number": 1, "start_char": 0, "end_char": 100},
            {"page_number": 2, "start_char": 100, "end_char": 180},
        ]}

    def test_page_boundary_and_cross_page_chunk(self):
        chunks = [{"start_char": 0, "end_char": 100},
                  {"start_char": 100, "end_char": 180},
                  {"start_char": 90, "end_char": 110}]
        attach_pdf_pages(chunks, self.paper, 180)
        self.assertEqual([(c["pdf_page_start"], c["pdf_page_end"]) for c in chunks], [(1, 1), (2, 2), (1, 2)])

    def test_invalid_or_incomplete_map_rejected(self):
        with self.assertRaises(ValueError):
            attach_pdf_pages([], self.paper, 181)
        self.paper["page_map"][1]["start_char"] = 101
        with self.assertRaises(ValueError):
            attach_pdf_pages([], self.paper, 180)

    def test_original_markdown_without_pdf_map_unchanged(self):
        chunk = {"start_char": 0, "end_char": 20}
        attach_pdf_pages([chunk], {"paper_id": "P001"}, 20)
        self.assertNotIn("pdf_page_start", chunk)


if __name__ == "__main__":
    unittest.main()
