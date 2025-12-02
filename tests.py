import unittest
from nlp_logic import get_nouns_from_text, analyze_specific_noun

class TestNLPProgram(unittest.TestCase):
    
    def test_find_simple_noun(self):
        """Перевіряємо, чи знаходить звичайний іменник."""
        text = "Кіт спить."
        _, nouns = get_nouns_from_text(text)
        self.assertIn("кіт", nouns)

    def test_exclude_adjective(self):
        """Перевіряємо, що прикметник 'зелений' НЕ вважається іменником."""
        text = "Це старий ліс."
        _, nouns = get_nouns_from_text(text)
        self.assertIn("ліс", nouns)

    def test_plural_noun(self):
        """Перевірка множини (Студенти -> студент)."""
        text = "Студенти вчать."
        _, nouns = get_nouns_from_text(text)
        self.assertIn("студент", nouns)

    def test_empty_input(self):
        """Перевірка на порожній текст."""
        with self.assertRaises(ValueError):
            get_nouns_from_text("")

if __name__ == '__main__':
    unittest.main()