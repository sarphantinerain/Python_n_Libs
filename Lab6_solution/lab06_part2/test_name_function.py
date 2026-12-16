import unittest

from name_function import formatted_name


class NamesTestCase(unittest.TestCase):
    def test_first_last_name(self):
        self.assertEqual(formatted_name("vasya", "pupkin"), "Vasya Pupkin")

    def test_middle_name(self):
        self.assertEqual(formatted_name("иван", "петров", "иванович"), "Иван Иванович Петров")

    def test_surrounding_whitespace(self):
        self.assertEqual(formatted_name(" Анна ", " Орлова ", " "), "Анна Орлова")


if __name__ == "__main__":
    unittest.main()
