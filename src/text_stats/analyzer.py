"""Core text analysis helpers."""


def normalize_text(text: str) -> str:
    """Use a single newline representation on every platform."""

    return text.replace("\r\n", "\n").replace("\r", "\n")
