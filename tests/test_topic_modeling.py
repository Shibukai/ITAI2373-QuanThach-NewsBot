import unittest
from src.analysis.topic_modeler import TopicDiscoveryEngine


class TestTopicModeling(unittest.TestCase):
    def test_lda_topics(self):
        docs = [
            "Stock market earnings revenue bank economy growth",
            "Football match team player goal tournament championship",
            "Artificial intelligence software cloud chip technology computer",
            "Government election senate policy vote legislation",
        ]
        engine = TopicDiscoveryEngine(n_topics=2, method="lda")
        mat = engine.fit_transform(docs)
        self.assertEqual(mat.shape, (4, 2))
        words = engine.get_topic_words(0, n_words=3)
        self.assertEqual(len(words), 3)


if __name__ == "__main__":
    unittest.main()
