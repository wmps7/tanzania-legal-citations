import unittest
from citations import extract

class CitationTests(unittest.TestCase):
    def test_statute(self):
        result = extract("Companies Act, Cap 212 [R.E. 2023], s 16")[0]
        self.assertEqual(result["fields"]["chapter"], "212")
        self.assertEqual(result["fields"]["section"], "16")
        self.assertEqual(result["verification"], "unverified")

    def test_case(self):
        self.assertEqual(extract("[2025] TZCA 999")[0]["kind"], "neutral_case")

    def test_no_match(self):
        self.assertEqual(extract("No citation here"), [])

    def test_notice(self):
        self.assertEqual(extract("GN No 158N of 2026")[0]["fields"]["number"], "158N")

if __name__ == "__main__":
    unittest.main()
