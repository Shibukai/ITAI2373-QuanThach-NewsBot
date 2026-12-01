import unittest
from src.newsbot_system import NewsBot2System


class TestIntegration(unittest.TestCase):
    def test_end_to_end_pipeline(self):
        bot = NewsBot2System()
        sample = (
            "Apple Inc. reported strong quarterly revenue growth of 12 percent today. "
            "CEO Tim Cook highlighted new AI software features and positive consumer demand across global markets."
        )
        bot.index_corpus([sample, "Local sports team wins finals game in dramatic overtime.", "Senate debates new climate policy bill."])
        res = bot.analyze_article(sample)
        self.assertTrue(res["success"])
        self.assertIn(res["sentiment"]["label"], ["Positive", "Neutral", "Negative"])
        self.assertTrue(len(res["summary"]) > 10)
        q_res = bot.ask("Show me positive tech news about Apple")
        self.assertIn("response", q_res)


if __name__ == "__main__":
    unittest.main()
