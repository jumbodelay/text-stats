import unittest

from text_stats.analyzer import count_characters


class CharacterCountTests(unittest.TestCase):
    def test_counts_plain_text(self) -> None:
        self.assertEqual(count_characters("hello"), 5)

    def test_normalizes_windows_newlines(self) -> None:
        self.assertEqual(count_characters("a\r\nb"), 3)


if __name__ == "__main__":
    unittest.main()
