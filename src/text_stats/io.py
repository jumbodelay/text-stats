"""Input helpers for text-stats."""

from pathlib import Path


def read_text(path: str | Path) -> str:
    """Read a UTF-8 encoded text file."""

    return Path(path).read_text(encoding="utf-8")
