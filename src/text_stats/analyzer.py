"""Core text analysis helpers."""


def normalize_text(text: str) -> str:
    """Use a single newline representation on every platform."""

    return text.replace("\r\n", "\n").replace("\r", "\n")


def count_characters(text: str) -> int:
    """Count characters after normalizing newlines."""

    return len(normalize_text(text))
