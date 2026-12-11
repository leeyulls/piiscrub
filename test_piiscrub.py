import unittest
from piiscrub import scrub_text

class TestPiiScrub(unittest.TestCase):
    def test_reversible_tokens(self):
        sample = "User alex@example.com from 198.51.100.42 called 010-5555-0199; retry alex@example.com"
        cleaned, vault = scrub_text(sample)
        self.assertIn("[EMAIL_1]", cleaned)
        self.assertIn("[IP_1]", cleaned)
        self.assertIn("[PHONE_1]", cleaned)
        self.assertEqual(cleaned.count("[EMAIL_1]"), 2)
        self.assertEqual(vault["[EMAIL_1]"], "alex@example.com")

if __name__ == "__main__":
    unittest.main()
