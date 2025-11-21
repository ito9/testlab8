import unittest
from Lab7 import nice_substring

class TestFindSubstring(unittest.TestCase):
    def test_(self):
        result = nice_substring("YazaAay")
        self.assertEqual(result,"aAa")
    
    def test_short(self):
        result = nice_substring("c")
        self.assertEqual(result, "")
    
if __name__ == '__main__':
    unittest.main()
