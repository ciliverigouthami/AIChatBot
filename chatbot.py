import json
import random
import re
from difflib import SequenceMatcher


class Chatbot:

    def __init__(self, intents_file):

        self.intents_file = intents_file
        self.intents = self.load_intents()

    # ---------------------------------------------------------
    # Load intents
    # ---------------------------------------------------------

    def load_intents(self):

        with open(
            self.intents_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        return data["intents"]

    # ---------------------------------------------------------
    # Clean text
    # ---------------------------------------------------------

    def clean_text(self, text):

        text = text.lower()

        text = re.sub(
            r"[^a-zA-Z0-9\s]",
            "",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        ).strip()

        return text

    # ---------------------------------------------------------
    # Calculate similarity
    # ---------------------------------------------------------

    def similarity(self, user_input, pattern):

        user_input = self.clean_text(user_input)
        pattern = self.clean_text(pattern)

        if not user_input or not pattern:
            return 0

        # Exact match
        if user_input == pattern:
            return 1.0

        # Sequence similarity
        sequence_score = SequenceMatcher(
            None,
            user_input,
            pattern
        ).ratio()

        # Word similarity
        user_words = set(
            user_input.split()
        )

        pattern_words = set(
            pattern.split()
        )

        if user_words and pattern_words:

            common_words = (
                user_words.intersection(
                    pattern_words
                )
            )

            word_score = (
                len(common_words)
                /
                max(
                    len(user_words),
                    len(pattern_words)
                )
            )

        else:

            word_score = 0

        # Combined score
        final_score = (
            sequence_score * 0.6
        ) + (
            word_score * 0.4
        )

        return final_score

    # ---------------------------------------------------------
    # Find best intent
    # ---------------------------------------------------------

    def find_best_intent(self, user_input):

        best_score = 0
        best_intent = None

        for intent in self.intents:

            for pattern in intent["patterns"]:

                score = self.similarity(
                    user_input,
                    pattern
                )

                if score > best_score:

                    best_score = score
                    best_intent = intent

        if best_score >= 0.40:

            return (
                best_intent,
                best_score
            )

        return (
            None,
            best_score
        )

    # ---------------------------------------------------------
    # Get predefined response
    # ---------------------------------------------------------

    def get_predefined_response(self, user_input):

        intent, score = (
            self.find_best_intent(
                user_input
            )
        )

        if intent is not None:

            response = random.choice(
                intent["responses"]
            )

            return response, score

        return None, score

    # ---------------------------------------------------------
    # Fallback response
    # ---------------------------------------------------------

    def fallback_response(self, user_input):

        return (
            "I'm sorry, I don't have an answer for that "
            "question yet. Please try asking about topics "
            "such as Artificial Intelligence, Machine Learning, "
            "Python, programming, databases, cloud computing, "
            "courses, fees, internships, careers, or education."
        )

    # ---------------------------------------------------------
    # Main chatbot response
    # ---------------------------------------------------------

    def get_response(self, user_input):

        if not user_input:

            return "Please enter a message."

        # First search predefined knowledge
        response, score = (
            self.get_predefined_response(
                user_input
            )
        )

        # If matching answer is found
        if response is not None:

            return response

        # Otherwise fallback
        return self.fallback_response(
            user_input
        )