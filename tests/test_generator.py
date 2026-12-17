import string
import unittest

from passwortgenerator.generator import generate_password


class PasswordGeneratorTests(unittest.TestCase):
    def test_password_has_requested_length(self) -> None:
        password = generate_password(24)
        self.assertEqual(len(password), 24)

    def test_password_contains_each_selected_category(self) -> None:
        password = generate_password(20)

        self.assertTrue(any(character in string.ascii_lowercase for character in password))
        self.assertTrue(any(character in string.ascii_uppercase for character in password))
        self.assertTrue(any(character in string.digits for character in password))
        self.assertTrue(any(character in string.punctuation for character in password))

    def test_ambiguous_characters_can_be_excluded(self) -> None:
        password = generate_password(
            40,
            exclude_ambiguous=True,
        )

        self.assertFalse(set(password) & set("Il1O0o"))

    def test_no_selected_category_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            generate_password(
                16,
                include_lowercase=False,
                include_uppercase=False,
                include_digits=False,
                include_symbols=False,
            )

    def test_length_must_fit_selected_categories(self) -> None:
        with self.assertRaises(ValueError):
            generate_password(
                3,
                include_lowercase=True,
                include_uppercase=True,
                include_digits=True,
                include_symbols=True,
            )


if __name__ == "__main__":
    unittest.main()
