import unittest
from add import add
from subtract import subtract

class CalculatorTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(4, 3), 7)

    def test_subtract(self):
        self.assertEqual(subtract(4, 3), 1)

if __name__ == "__main__":
    unittest.main()
