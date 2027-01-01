import unittest
from server import date_code, normalize, plain_text


class FeedTests(unittest.TestCase):
    def test_date_code(self):
        self.assertEqual(date_code("2024-09-18"), "240918")
        with self.assertRaises(ValueError):
            date_code("invalid")

    def test_text(self):
        self.assertEqual(plain_text("<b>Moon</b> &amp; stars"), "Moon & stars")

    def test_normalize(self):
        self.assertEqual(normalize({"title": "<b>Earth</b>", "media_type": "image"})["title"], "Earth")


if __name__ == "__main__":
    unittest.main()
