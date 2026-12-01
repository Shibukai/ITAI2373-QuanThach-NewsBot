import unittest
from src.data_processing.text_preprocessor import TextPreprocessor


class TestPreprocessing(unittest.TestCase):
    def test_clean_and_preprocess(self):
        tp = TextPreprocessor()
        raw = "<p>Apple Inc. announced record earnings! Visit https://example.com or email info@test.com.</p>"
        cleaned = tp.clean_text(raw)
        self.assertNotIn("https", cleaned)
        self.assertNotIn("<p>", cleaned)
        processed = tp.preprocess_text(raw)
        self.assertIn("apple", processed)


if __name__ == "__main__":
    unittest.main()
