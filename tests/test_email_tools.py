import unittest
from email_tools import parse_json, validate_email, validate_category

class EmailToolsTests(unittest.TestCase):
    def test_parse_json(self):
        self.assertEqual(parse_json('```json\n{"action":"Generate Email"}\n```')["action"], "Generate Email")
    def test_validate_email(self):
        self.assertEqual(validate_email({"subject":" Hello ", "body":" Body "}),
                         {"subject":"Hello", "body":"Body"})
    def test_reject_empty_body(self):
        with self.assertRaises(ValueError):
            validate_email({"subject":"Hello", "body":""})
    def test_category(self):
        self.assertEqual(validate_category({"category":"Work","reason":"Project update"})["category"], "Work")
    def test_reject_bad_category(self):
        with self.assertRaises(ValueError):
            validate_category({"category":"Other","reason":"x"})

if __name__ == "__main__":
    unittest.main()
