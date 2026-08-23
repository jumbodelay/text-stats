"""Data models returned by the analyzer."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TextStats:
    """Basic measurements for a piece of text."""

    characters: int
    words: int
    lines: int
    unique_words: int
