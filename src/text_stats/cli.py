"""Command-line interface for text-stats."""

import argparse
import json
import sys
from dataclasses import asdict

from .analyzer import analyze, top_words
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
    parser.add_argument("--top", type=int, default=0, metavar="N", help="show N common words")
    parser.add_argument("--case-sensitive", action="store_true", help="preserve word case")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""

    args = build_parser().parse_args(argv)
    try:
        text = read_text(args.file) if args.file else sys.stdin.read()
    except FileNotFoundError:
        print(f"text-stats: file not found: {args.file}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print(f"text-stats: file is not valid UTF-8: {args.file}", file=sys.stderr)
        return 2
    stats = analyze(text, case_sensitive=args.case_sensitive)
    common = top_words(text, args.top, case_sensitive=args.case_sensitive)
    if args.json:
        payload = asdict(stats)
        if common:
            payload["top_words"] = dict(common)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    print(f"Characters: {stats.characters}")
    print(f"Words: {stats.words}")
    print(f"Lines: {stats.lines}")
    print(f"Unique words: {stats.unique_words}")
    if common:
        print("Top words:")
        for word, count in common:
            print(f"  {word}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
