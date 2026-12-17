import unittest
from app import retrieve_answer

class ChatbotTests(unittest.TestCase):
    def setUp(self):
        self.kb = [
            {"question":"What is cloud computing?", "answer":"Computing resources delivered over the internet."},
            {"question":"How do I contact support?", "answer":"Email support@example.com."}
        ]

    def test_retrieves_matching_answer(self):
        result = retrieve_answer("Explain cloud computing", self.kb)
        self.assertIn("internet", result["answer"])

    def test_unknown_question_uses_fallback(self):
        result = retrieve_answer("What is my favourite colour?", self.kb)
        self.assertIsNone(result["matched_question"])

if __name__ == "__main__":
    unittest.main()
