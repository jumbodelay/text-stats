# text-stats

`text-stats` is a tiny, dependency-free Python command-line tool for inspecting
plain text. It reports character, word, line, and unique-word counts.

## Features

- Reads UTF-8 files or standard input
- Produces human-readable or JSON output
- Shows the most common words
- Supports case-sensitive analysis
- Uses only the Python standard library

## Requirements

- Python 3.10 or newer

## Installation

```bash
python -m pip install .
```

## Usage

Analyze a file:

```bash
text-stats examples/sample.txt
```

Show the three most common words as JSON:

```bash
text-stats examples/sample.txt --top 3 --json
```

Read from standard input:

```bash
printf "hello world" | text-stats
```

## Development

Run the test suite without third-party tools:

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT
