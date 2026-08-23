import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from text_stats.cli import main


class CliTests(unittest.TestCase):
    def test_json_file_output(self) -> None:
        with TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_text("hello world", encoding="utf-8")
            output = io.StringIO()
            with redirect_stdout(output):
                exit_code = main([str(path), "--json"])

        self.assertEqual(exit_code, 0)
        self.assertEqual(json.loads(output.getvalue())["words"], 2)

    def test_missing_file_returns_error(self) -> None:
        self.assertEqual(main(["does-not-exist.txt"]), 2)


if __name__ == "__main__":
    unittest.main()
