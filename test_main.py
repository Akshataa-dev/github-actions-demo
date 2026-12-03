
import unittest
from main import add_numbers

class TestAddition(unittest.TestCase):

    def test_add_numbers(self):
        self.assertEqual(add_numbers(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add_numbers(-5, 5), 0)

    def test_zero(self):
        self.assertEqual(add_numbers(0, 0), 0)

if __name__ == "__main__":
    unittest.main()
