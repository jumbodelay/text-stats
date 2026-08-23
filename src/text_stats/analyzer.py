"""Core text analysis helpers."""

import re

WORD_PATTERN = re.compile(r"\b[\w'-]+\b", re.UNICODE)


def normalize_text(text: str) -> str:
    """Use a single newline representation on every platform."""

    return text.replace("\r\n", "\n").replace("\r", "\n")


def count_characters(text: str) -> int:
    """Count characters after normalizing newlines."""

    return len(normalize_text(text))


def count_words(text: str) -> int:
    """Count word-like tokens, including apostrophes and hyphens."""

    return len(WORD_PATTERN.findall(normalize_text(text)))


def count_lines(text: str) -> int:
    """Count logical lines and treat empty text as zero lines."""

    normalized = normalize_text(text)
    return 0 if not normalized else normalized.count("\n") + 1
