"""Core text analysis helpers."""

import re

from .models import TextStats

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


def analyze(text: str) -> TextStats:
    """Return all basic text measurements in one object."""

    tokens = [word.lower() for word in WORD_PATTERN.findall(normalize_text(text))]
    return TextStats(
        characters=count_characters(text),
        words=count_words(text),
        lines=count_lines(text),
        unique_words=len(set(tokens)),
    )
