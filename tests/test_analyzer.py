import unittest

from text_stats.analyzer import count_characters, count_lines, count_words


class CharacterCountTests(unittest.TestCase):
    def test_counts_plain_text(self) -> None:
        self.assertEqual(count_characters("hello"), 5)

    def test_normalizes_windows_newlines(self) -> None:
        self.assertEqual(count_characters("a\r\nb"), 3)


class WordCountTests(unittest.TestCase):
    def test_counts_words(self) -> None:
        self.assertEqual(count_words("one two three"), 3)

    def test_keeps_hyphenated_words_together(self) -> None:
        self.assertEqual(count_words("small-scale test"), 2)


class LineCountTests(unittest.TestCase):
    def test_empty_text_has_no_lines(self) -> None:
        self.assertEqual(count_lines(""), 0)

    def test_counts_multiple_lines(self) -> None:
        self.assertEqual(count_lines("first\nsecond\nthird"), 3)


if __name__ == "__main__":
    unittest.main()
