import unittest
from model import analyze

class ResumeTests(unittest.TestCase):
    def test_overlap(self):
        result = analyze("Python SQL Git", "Python SQL Docker")
        self.assertIn("Python", result["matched"])
        self.assertIn("Docker", result["missing"])
        self.assertTrue(0 < result["similarity"] < 1)
    def test_identical(self):
        self.assertAlmostEqual(analyze("Python SQL", "Python SQL")["similarity"], 1)
    def test_empty(self):
        with self.assertRaises(ValueError):
            analyze("", "Python")

if __name__ == "__main__":
    unittest.main()
