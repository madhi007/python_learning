import unittest
from arthematic_functions import add, sub, mul, div, rem, pow
print("Testing Arthematic Functions")
class TestArthematicFunctions(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2,3), 5)
    def test_sub(self):
        self.assertEqual(sub(5,3), 2)
    def test_mul(self):
        self.assertEqual(mul(2,3), 6)
    def test_pow(self):
        self.assertEqual(pow(2,3), 8)
    def test_div(self):
        self.assertEqual(div(6,3), 2)
    def test_rem(self):
        self.assertEqual(rem(7,3), 1)
if __name__ == "__main__":
    unittest.main()
