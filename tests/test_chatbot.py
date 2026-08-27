import unittest

from chatbot import Chatbot


class TestChatbot(unittest.TestCase):

    @classmethod
    def setUpClass(cls):

        cls.chatbot = Chatbot(
            "data/intents.json"
        )

    # -----------------------------------------------------
    # Test greeting
    # -----------------------------------------------------

    def test_greeting(self):

        intent, score = (
            self.chatbot.find_best_intent(
                "hello"
            )
        )

        self.assertIsNotNone(
            intent
        )

        self.assertEqual(
            intent["tag"],
            "greeting"
        )

    # -----------------------------------------------------
    # Test courses
    # -----------------------------------------------------

    def test_courses(self):

        intent, score = (
            self.chatbot.find_best_intent(
                "what courses are available"
            )
        )

        self.assertIsNotNone(
            intent
        )

        self.assertEqual(
            intent["tag"],
            "courses"
        )

    # -----------------------------------------------------
    # Test AIML
    # -----------------------------------------------------

    def test_aiml(self):

        intent, score = (
            self.chatbot.find_best_intent(
                "tell me about AIML"
            )
        )

        self.assertIsNotNone(
            intent
        )

        self.assertEqual(
            intent["tag"],
            "aiml"
        )

    # -----------------------------------------------------
    # Test internship
    # -----------------------------------------------------

    def test_internship(self):

        intent, score = (
            self.chatbot.find_best_intent(
                "are internships available"
            )
        )

        self.assertIsNotNone(
            intent
        )

        self.assertEqual(
            intent["tag"],
            "internship"
        )

    # -----------------------------------------------------
    # Test unknown question
    # -----------------------------------------------------

    def test_unknown_question(
        self
    ):

        intent, score = (
            self.chatbot.find_best_intent(
                "tell me about quantum computing"
            )
        )

        self.assertIsNone(
            intent
        )


if __name__ == "__main__":

    unittest.main()