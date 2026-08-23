"""Command-line interface for text-stats."""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""

    return argparse.ArgumentParser(
        prog="text-stats",
        description="Count characters, words, and lines in text.",
    )


def main(argv: list[str] | None = None) -> int:
    """Run the command-line application."""

    build_parser().parse_args(argv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
