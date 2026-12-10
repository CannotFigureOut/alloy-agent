"""Traceable Markdown chunks, without changing or dropping source text.

Only the embedding context is shortened. ``text`` always equals the exact
half-open character interval in the input. Token budgets include the formatted
title/section context and any model-specific prefix. Offsets are Python Unicode
character offsets, not UTF-8 byte offsets.
"""

from __future__ import annotations

import bisect
import re
from typing import Callable


def make_embedding_text(title: str, section: str, text: str) -> str:
    """Format a passage for embedding; no source content is normalized."""
    context = ""
    if title.strip():
        context += f"Title: {title.strip()}\n"
    if section.strip():
        context += f"Section: {section.strip()}\n"
    return "passage: " + context + text


def make_plain_embedding_text(title: str, section: str, text: str) -> str:
    """Format sentence-model input without retrieval instruction prefixes.

    ``chunk_markdown`` clips the context to its token allowance before calling
    this formatter; the source text itself is always preserved verbatim.
    """
    context = [value.strip() for value in (title, section) if value.strip()]
    return "\n".join(context + [text])


def make_raw_embedding_text(title: str, section: str, text: str) -> str:
    """Encode the exact passage; keep titles/sections in separate metadata."""
    return text


def _fitting_prefix(value: str, fits: Callable[[str], bool]) -> str:
    """Return a verified fitting prefix; correctness does not require maximality.

    Tokenizers are not perfectly monotonic over character prefixes. Binary
    search may therefore omit a slightly longer fitting prefix, but every
    accepted candidate is explicitly measured and cannot exceed its budget.
    """
    if fits(value):
        return value
    low, high = 0, len(value)
    while low < high:
        middle = (low + high + 1) // 2
        if fits(value[:middle]):
            low = middle
        else:
            high = middle - 1
    return value[:low]


def _context(
    title: str,
    section: str,
    count: Callable[[str], int],
    budget: int,
    formatter: Callable[[str, str, str], str],
) -> tuple[str, str]:
    # Leave most of each passage for source material. Inputs are capped before
    # tokenization to avoid repeatedly encoding pathological, enormous titles.
    base = count(formatter("", "", ""))
    allowance = max(base, min(96, budget // 4))
    title_budget = base + (allowance - base) // 2 if section.strip() else allowance
    short_title = _fitting_prefix(
        title.strip()[:512],
        lambda candidate: count(formatter(candidate, "", "")) <= title_budget,
    )
    short_section = _fitting_prefix(
        section.strip()[:512],
        lambda candidate: count(formatter(short_title, candidate, "")) <= allowance,
    )
    return short_title, short_section


def _sections(text: str) -> list[tuple[int, int, str]]:
    """Find ATX/Setext headings, ignoring heading-like text in fenced code."""
    lines = text.splitlines(keepends=True)
    positions = []
    offset = 0
    for line in lines:
        positions.append(offset)
        offset += len(line)
    headings: list[tuple[int, int, str]] = []
    fence_char = ""
    fence_size = 0
    previous_plain = False
    for index, line in enumerate(lines):
        content = line.rstrip("\r\n")
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})", content)
        if fence_char:
            if re.match(r"^ {0,3}" + re.escape(fence_char) + r"{" + str(fence_size) + r",}[ \t]*$", content):
                fence_char = ""
                fence_size = 0
            previous_plain = False
            continue
        if fence:
            fence_char = fence.group(1)[0]
            fence_size = len(fence.group(1))
            previous_plain = False
            continue
        atx = re.match(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|[ \t]*)$", content)
        if atx:
            label = re.sub(r"[ \t]+#+[ \t]*$", "", atx.group(2) or "").strip()
            headings.append((positions[index], len(atx.group(1)), label))
            previous_plain = False
            continue
        underline = re.match(r"^ {0,3}(=+|-+)[ \t]*$", content)
        if underline and previous_plain and index:
            headings.append((positions[index - 1], 1 if underline.group(1)[0] == "=" else 2, lines[index - 1].strip()))
            previous_plain = False
            continue
        previous_plain = bool(content.strip()) and not content.startswith("    ")

    if not headings:
        return [(0, len(text), "")]
    sections = []
    if headings[0][0] > 0:
        sections.append((0, headings[0][0], ""))
    stack: list[tuple[int, str]] = []
    for index, (start, level, label) in enumerate(headings):
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, label))
        end = headings[index + 1][0] if index + 1 < len(headings) else len(text)
        sections.append((start, end, " > ".join(label for _, label in stack if label)))
    return sections


def _paragraphs(text: str, start: int, end: int) -> list[tuple[int, int]]:
    spans = []
    cursor = start
    for match in re.finditer(r"\r?\n[ \t]*\r?\n", text[start:end]):
        boundary = start + match.end()
        spans.append((cursor, boundary))
        cursor = boundary
    if cursor < end:
        spans.append((cursor, end))
    return spans


def _prefix_end(text: str, start: int, end: int, fits: Callable[[str], bool]) -> int:
    """Find a fitting interval with bounded probe growth for very long blocks."""
    if start >= end:
        return start
    if not fits(text[start:start + 1]):
        raise ValueError("max_tokens is too small for the formatted context and one source character")
    low = 1
    high = min(128, end - start)
    while fits(text[start:start + high]):
        low = high
        if high == end - start:
            return end
        high = min(end - start, high * 2)
    while low < high:
        middle = (low + high + 1) // 2
        if fits(text[start:start + middle]):
            low = middle
        else:
            high = middle - 1
    return start + low


def _split_long(text: str, start: int, end: int, fits: Callable[[str], bool], count: Callable[[str], int], overlap: int):
    # Row boundaries keep a Markdown table row intact whenever a row fits.
    # Sentence boundaries deliberately exclude decimal points such as 13.5.
    preferred = sorted({
        start + match.end()
        for match in re.finditer(r"\r?\n|[。！？；][\"'”’）)\]]*[ \t]*|[.!?;][\"'”’)\]]*(?=\s|$)[ \t]*", text[start:end])
    })
    cursor = start
    while cursor < end:
        hard_end = _prefix_end(text, cursor, end, fits)
        boundary = hard_end
        if hard_end < end:
            position = bisect.bisect_right(preferred, hard_end) - 1
            # Avoid tiny chunks when the only earlier boundary is far away.
            floor = cursor + max(1, (hard_end - cursor) // 2)
            while position >= 0 and preferred[position] >= floor:
                candidate = preferred[position]
                if fits(text[cursor:candidate]):
                    boundary = candidate
                    break
                position -= 1
        yield cursor, boundary
        if boundary == end:
            break
        if overlap <= 0 or boundary <= cursor + 1:
            cursor = boundary
            continue
        # Select a suffix that fits the requested overlap. Never allow overlap
        # to consume the whole chunk: every subsequent chunk must progress.
        low, high = cursor + 1, boundary
        while low < high:
            middle = (low + high) // 2
            if count(text[middle:boundary]) <= overlap:
                high = middle
            else:
                low = middle + 1
        next_cursor = low
        while next_cursor < boundary and count(text[next_cursor:boundary]) > overlap:
            next_cursor += 1
        # Ensure the next window can include at least one NEW source character,
        # even when callers request overlap larger than the passage budget.
        while next_cursor < boundary and not fits(text[next_cursor:boundary + 1]):
            next_cursor += 1
        cursor = next_cursor


def chunk_markdown(
    text: str,
    token_count: Callable[[str], int],
    title: str = "",
    max_tokens: int = 384,
    overlap_tokens: int = 40,
    format_embedding: Callable[[str, str, str], str] = make_embedding_text,
) -> list[dict]:
    """Split Markdown into exact, source-addressable, token-bounded passages.

    Complete paragraphs are packed together inside a heading section. Oversize
    paragraphs/tables use sentence/line boundaries where possible, then a
    token-aware character split as a fallback. Only those oversize blocks
    overlap. Every non-whitespace source character occurs in at least one
    chunk. ``token_count`` must count the actual model input, including special
    tokens if the encoder adds them. ``format_embedding`` receives the clipped
    title, clipped section path, and exact source text. Its default preserves
    the E5 passage format; sentence encoders can use ``make_plain_embedding_text``.
    """
    if not isinstance(max_tokens, int) or max_tokens < 1:
        raise ValueError("max_tokens must be a positive integer")
    if not isinstance(overlap_tokens, int) or overlap_tokens < 0:
        raise ValueError("overlap_tokens must be a nonnegative integer")
    if not text.strip():
        return []
    if token_count(format_embedding("", "", "")) >= max_tokens:
        raise ValueError("max_tokens must leave room after the formatter and special tokens")

    line_starts = [0] + [match.end() for match in re.finditer(r"\n", text)]
    chunks: list[dict] = []
    for section_start, section_end, section in _sections(text):
        short_title, short_section = _context(title, section, token_count, max_tokens, format_embedding)

        def fits(value: str) -> bool:
            return token_count(format_embedding(short_title, short_section, value)) <= max_tokens

        def emit(start: int, end: int) -> None:
            source = text[start:end]
            if not source.strip():
                return
            embedding = format_embedding(short_title, short_section, source)
            measured = token_count(embedding)
            if measured > max_tokens:
                raise AssertionError("internal chunk token budget violation")
            chunks.append({
                "chunk_index": len(chunks),
                "text": source,
                "embedding_text": embedding,
                "section_path": section,
                "start_char": start,
                "end_char": end,
                "start_line": bisect.bisect_right(line_starts, start),
                "end_line": bisect.bisect_right(line_starts, end - 1),
                "token_count": measured,
            })

        pending: tuple[int, int] | None = None
        for start, end in _paragraphs(text, section_start, section_end):
            if pending and fits(text[pending[0]:end]):
                pending = (pending[0], end)
                continue
            if pending:
                emit(*pending)
                pending = None
            if fits(text[start:end]):
                pending = (start, end)
            else:
                for piece_start, piece_end in _split_long(text, start, end, fits, token_count, overlap_tokens):
                    emit(piece_start, piece_end)
        if pending:
            emit(*pending)
    return chunks
