import unittest

from text_stats.analyzer import count_characters, count_words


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


if __name__ == "__main__":
    unittest.main()
