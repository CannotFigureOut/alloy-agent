"""No model/download needed: character counts make budgets deterministic."""

import unittest

from semantic_db.chunking import chunk_markdown, make_embedding_text, make_plain_embedding_text


class ChunkingTests(unittest.TestCase):
    def assert_valid(self, source, chunks, budget, counter=len, prefix="passage: "):
        covered = [False] * len(source)
        for index, chunk in enumerate(chunks):
            self.assertEqual(chunk["chunk_index"], index)
            start, end = chunk["start_char"], chunk["end_char"]
            self.assertGreater(end, start)
            self.assertEqual(chunk["text"], source[start:end])
            self.assertEqual(chunk["token_count"], counter(chunk["embedding_text"]))
            self.assertLessEqual(chunk["token_count"], budget)
            if prefix is not None:
                self.assertTrue(chunk["embedding_text"].startswith(prefix))
            self.assertEqual(chunk["start_line"], source.count("\n", 0, start) + 1)
            self.assertEqual(chunk["end_line"], source.count("\n", 0, end - 1) + 1)
            covered[start:end] = [True] * (end - start)
        self.assertTrue(all(flag or source[index].isspace() for index, flag in enumerate(covered)))

    def test_chinese_headings_and_numbers(self):
        source = "前言\n\n# 铝合金研究\n\n6082\n\n## 力学性能\n\n抗拉强度为335 MPa，伸长率13.5%。\n\n## 热处理\n\n180 ℃，8 h。尾字"
        chunks = chunk_markdown(source, len, title="示例论文", max_tokens=110, overlap_tokens=10)
        self.assert_valid(source, chunks, 110)
        self.assertTrue(any("6082" in chunk["text"] for chunk in chunks))
        self.assertTrue(any(chunk["section_path"] == "铝合金研究 > 力学性能" for chunk in chunks))
        self.assertTrue(chunks[-1]["text"].endswith("尾字"))
        self.assertFalse(any("## 热处理" in chunk["text"] and "抗拉强度" in chunk["text"] for chunk in chunks))

    def test_long_paragraph_overlap_and_full_coverage(self):
        source = "首" + "超长段落6082强度335MPa。" * 100 + "尾"
        chunks = chunk_markdown(source, len, title="题名", max_tokens=110, overlap_tokens=15)
        self.assert_valid(source, chunks, 110)
        self.assertGreater(len(chunks), 10)
        for left, right in zip(chunks, chunks[1:]):
            self.assertGreater(left["end_char"], right["start_char"])
            self.assertGreater(right["end_char"], left["end_char"])
            self.assertLessEqual(left["end_char"] - right["start_char"], 15)

    def test_long_unbroken_string(self):
        source = "铝" * 4000 + "9999"
        chunks = chunk_markdown(source, len, max_tokens=96, overlap_tokens=12)
        self.assert_valid(source, chunks, 96)
        self.assertEqual(chunks[0]["start_char"], 0)
        self.assertEqual(chunks[-1]["end_char"], len(source))

    def test_table_rows_are_preserved_when_they_fit(self):
        rows = ["| 试样 | 强度 |", "| --- | --- |"] + [f"| S{i:02} | {300 + i} MPa |" for i in range(25)]
        source = "# 表格\n\n" + "\n".join(rows) + "\n"
        chunks = chunk_markdown(source, len, max_tokens=110, overlap_tokens=0)
        self.assert_valid(source, chunks, 110)
        for row in rows:
            self.assertTrue(any(row in chunk["text"] for chunk in chunks), row)

    def test_oversize_table_row_is_not_lost(self):
        source = "| 材料 | 描述 |\n| -- | -- |\n| 6082 | " + "超长描述" * 500 + " |\n最后"
        chunks = chunk_markdown(source, len, max_tokens=90, overlap_tokens=10)
        self.assert_valid(source, chunks, 90)

    def test_context_is_clipped_but_original_heading_is_preserved(self):
        heading = "非常长的标题" * 100
        source = "# " + heading + "\n\n实际段落。"
        chunks = chunk_markdown(source, len, title="长文献标题" * 1000, max_tokens=100, overlap_tokens=10)
        self.assert_valid(source, chunks, 100)
        self.assertEqual(chunks[-1]["section_path"], heading)

    def test_setext_and_fenced_headings(self):
        source = "论文题目\n=======\n\n正文\n\n```python\n# not a heading\nprint(6082)\n```\n\n子章节\n-----\n末尾"
        chunks = chunk_markdown(source, len, max_tokens=200)
        self.assert_valid(source, chunks, 200)
        self.assertEqual({chunk["section_path"] for chunk in chunks}, {"论文题目", "论文题目 > 子章节"})

    def test_crlf_and_special_tokens(self):
        source = "# 标题\r\n\r\n段落一335 MPa。\r\n\r\n段落二6082。\r\n"
        counter = lambda value: len(value) + 2
        chunks = chunk_markdown(source, counter, title="论文", max_tokens=65, overlap_tokens=5)
        self.assert_valid(source, chunks, 65, counter)

    def test_oversize_overlap_still_progresses(self):
        source = "abc" * 70
        chunks = chunk_markdown(source, len, max_tokens=30, overlap_tokens=1000)
        self.assert_valid(source, chunks, 30)
        self.assertLess(len(chunks), len(source))

    def test_empty_and_invalid_budget(self):
        self.assertEqual(chunk_markdown(" \n\t", len), [])
        with self.assertRaises(ValueError):
            chunk_markdown("正文", len, max_tokens=3)
        with self.assertRaises(ValueError):
            chunk_markdown("正文", len, overlap_tokens=-1)

    def test_embedding_format(self):
        self.assertEqual(make_embedding_text("论文", "结果", "335\n"), "passage: Title: 论文\nSection: 结果\n335\n")

    def test_default_formatter_preserves_existing_output(self):
        source = "# Results\n\nStrength 335 MPa.\n"
        implicit = chunk_markdown(source, len, title="Paper", max_tokens=384)
        explicit = chunk_markdown(source, len, title="Paper", max_tokens=384, format_embedding=make_embedding_text)
        self.assertEqual(implicit, explicit)
        self.assertEqual(implicit, [{
            "chunk_index": 0,
            "text": source,
            "embedding_text": "passage: Title: Paper\nSection: Results\n" + source,
            "section_path": "Results",
            "start_char": 0,
            "end_char": len(source),
            "start_line": 1,
            "end_line": 3,
            "token_count": len("passage: Title: Paper\nSection: Results\n" + source),
        }])

    def test_plain_formatter_preserves_bilingual_long_paragraphs_with_special_tokens(self):
        counter = lambda value: len(value) + 2
        for paragraph in (
            "铝合金强度335MPa，伸长率13.5%。" * 50,
            "The aluminium alloy has tensile strength of 335 MPa and elongation of 13.5%. " * 50,
        ):
            with self.subTest(language="zh" if paragraph.startswith("铝") else "en"):
                source = "# Results 结果\n\n" + paragraph + "尾 End"
                chunks = chunk_markdown(
                    source, counter, title="中文 English paper title " * 100,
                    max_tokens=128, overlap_tokens=16,
                    format_embedding=make_plain_embedding_text,
                )
                self.assert_valid(source, chunks, 128, counter, prefix=None)
                self.assertGreater(len(chunks), 5)
                self.assertEqual(chunks[-1]["end_char"], len(source))
                for chunk in chunks:
                    self.assertFalse(chunk["embedding_text"].startswith("passage: "))
                    self.assertFalse(chunk["embedding_text"].startswith("query: "))
                    self.assertTrue(chunk["embedding_text"].endswith(chunk["text"]))

    def test_custom_formatter_overhead_is_included_in_all_budgets(self):
        formatter = lambda title, section, text: "[CONTEXT]" + title + "|" + section + "[/CONTEXT]" + text
        counter = lambda value: len(value) + 2
        source = "# " + "Heading " * 30 + "\n\n" + "Sentence 6082. " * 50
        chunks = chunk_markdown(
            source, counter, title="Title " * 100, max_tokens=128,
            overlap_tokens=16, format_embedding=formatter,
        )
        self.assert_valid(source, chunks, 128, counter, prefix="[CONTEXT]")
        with self.assertRaisesRegex(ValueError, "formatter and special tokens"):
            chunk_markdown("text", counter, max_tokens=20, format_embedding=formatter)

    def test_plain_formatter_does_not_invent_instructions_or_normalize_source(self):
        self.assertEqual(make_plain_embedding_text("  Paper  ", " Results ", " 335\n"), "Paper\nResults\n 335\n")
        self.assertEqual(make_plain_embedding_text("", "", " 335\n"), " 335\n")


if __name__ == "__main__":
    unittest.main()
