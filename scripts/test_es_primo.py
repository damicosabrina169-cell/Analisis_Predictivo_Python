import unittest

from es_primo import es_primo


class TestEsPrimo(unittest.TestCase):
    def test_siete_es_primo(self):
        self.assertTrue(es_primo(7))

    def test_diez_no_es_primo(self):
        self.assertFalse(es_primo(10))

    def test_uno_no_es_primo(self):
        self.assertFalse(es_primo(1))


if __name__ == "__main__":
    unittest.main()
