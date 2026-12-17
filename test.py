"""Tests unitaris per a la pràctica de CI."""
import unittest
import transform


class TestStringMethods(unittest.TestCase):
    """Conjunt de proves unitàries."""

    def test_is_upper(self):
        """Comprova el primer cas de prova."""
        sting = transform.to_upper_case("hello")
        self.assertEqual(sting, "HELLO")

    def test_is_lower(self):
        """Comprova el segon cas de prova."""
        sting = transform.to_lower_case("HELLO")
        self.assertEqual(sting, "hello")

    def test_is_capitalize(self):
        """Comprova el tercer cas de prova."""
        sting = transform.to_capitalize("HELLO")
        self.assertEqual(sting, "Hello")


if __name__ == '__main__':
    unittest.main()
