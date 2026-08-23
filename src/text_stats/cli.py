"""Command-line interface for text-stats."""

import argparse

from .analyzer import analyze
from .io import read_text


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        prog="text-stats",
        description="Count characters, words, and lines in text.",
    )
    parser.add_argument("file", help="UTF-8 text file to analyze")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""

    args = build_parser().parse_args(argv)
    stats = analyze(read_text(args.file))
    print(f"Characters: {stats.characters}")
    print(f"Words: {stats.words}")
    print(f"Lines: {stats.lines}")
    print(f"Unique words: {stats.unique_words}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
