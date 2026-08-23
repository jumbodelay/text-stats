import unittest

from text_stats.analyzer import analyze, count_characters, count_lines, count_words, top_words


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


class WordSummaryTests(unittest.TestCase):
    def test_unique_words_ignore_case_by_default(self) -> None:
        self.assertEqual(analyze("Python python").unique_words, 1)

    def test_top_words_are_sorted_by_count(self) -> None:
        self.assertEqual(top_words("blue red blue", 2), [("blue", 2), ("red", 1)])


if __name__ == "__main__":
    unittest.main()
