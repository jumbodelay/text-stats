"""Command-line interface for text-stats."""

import argparse
import json
import sys
from dataclasses import asdict

from .analyzer import analyze
from .io import read_text


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""

    parser = argparse.ArgumentParser(
        prog="text-stats",
        description="Count characters, words, and lines in text.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="UTF-8 text file to analyze; omit to read standard input",
    )
    parser.add_argument("--json", action="store_true", help="print JSON output")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""

    args = build_parser().parse_args(argv)
    text = read_text(args.file) if args.file else sys.stdin.read()
    stats = analyze(text)
    if args.json:
        print(json.dumps(asdict(stats), ensure_ascii=False, indent=2))
        return 0
    print(f"Characters: {stats.characters}")
    print(f"Words: {stats.words}")
    print(f"Lines: {stats.lines}")
    print(f"Unique words: {stats.unique_words}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
