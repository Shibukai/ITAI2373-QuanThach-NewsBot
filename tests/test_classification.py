import unittest
from src.analysis.classifier import AdvancedNewsClassifier


class TestClassification(unittest.TestCase):
    def test_train_and_predict(self):
        texts = [
            "Apple launches new AI chip for laptops and cloud software",
            "Tech company releases faster processor and software update",
            "Stock market rallies as quarterly corporate profits beat forecasts",
            "Central bank holds interest rates steady amid inflation report",
            "National soccer team wins championship match in overtime",
            "Star player scores twice to lead league standings",
        ]
        labels = ["tech", "tech", "business", "business", "sport", "sport"]
        clf = AdvancedNewsClassifier(use_ensemble=False).train(texts, labels)
        res = clf.predict_with_confidence("New AI software update from Apple boosts computer speed")
        self.assertEqual(res["category"], "tech")
        self.assertGreater(res["confidence"], 0.3)


if __name__ == "__main__":
    unittest.main()
