import json
import random
import re
import sqlite3
from difflib import SequenceMatcher

import ollama


class Chatbot:

    def __init__(self, intents_file):

        self.intents_file = intents_file
        self.intents = self.load_intents()

        # Ollama model
        self.model = "llama3.2"

        # Local memory database
        self.memory_db = "chatbot_memory.db"

        self.create_memory_table()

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
    # Create memory database
    # ---------------------------------------------------------

    def create_memory_table(self):

        connection = sqlite3.connect(
            self.memory_db
        )

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL
            )
        """)

        connection.commit()
        connection.close()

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

        user_input = self.clean_text(
            user_input
        )

        pattern = self.clean_text(
            pattern
        )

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

        if best_score >= 0.70:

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

    def get_predefined_response(
        self,
        user_input
    ):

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
    # Search chatbot memory
    # ---------------------------------------------------------

    def find_memory(self, user_input):

        connection = sqlite3.connect(
            self.memory_db
        )

        cursor = connection.cursor()

        cursor.execute("""
            SELECT question, answer
            FROM memory
        """)

        memories = cursor.fetchall()

        connection.close()

        best_answer = None
        best_score = 0

        for question, answer in memories:

            score = self.similarity(
                user_input,
                question
            )

            if score > best_score:

                best_score = score
                best_answer = answer

        # Only use memory when reasonably similar
        if best_score >= 0.75:

            return best_answer

        return None

    # ---------------------------------------------------------
    # Save answer to memory
    # ---------------------------------------------------------

    def save_memory(
        self,
        question,
        answer
    ):

        connection = sqlite3.connect(
            self.memory_db
        )

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO memory
            (question, answer)
            VALUES (?, ?)
        """, (
            question,
            answer
        ))

        connection.commit()
        connection.close()

    # ---------------------------------------------------------
    # Ask Ollama AI
    # ---------------------------------------------------------

    def ask_ollama(self, user_input):

        system_prompt = """
You are a helpful AI chatbot for students.

Answer clearly, accurately, and briefly.

Rules:
1. For normal questions, answer in 2 to 4 sentences.
2. Keep answers short and student-friendly.
3. Do not repeat the question.
4. Do not add unnecessary background information.
5. For definitions, give a simple definition and one short explanation.
6. If the user asks for examples, give only 1 or 2 examples.
7. If the user asks for a detailed explanation, you may give a longer answer.
8. If the user asks for steps, use short numbered steps.
9. Answer general knowledge questions even if they are outside the chatbot's syllabus.
10. Never say that you cannot answer just because the question is outside the syllabus.
"""

        try:

            response = ollama.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": system_prompt
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                options={
                    "temperature": 0.2,
                    "num_predict": 100
                }
            )

            answer = response["message"]["content"].strip()

            return answer

        except Exception as error:

            print(
                "Ollama Error:",
                error
            )

            return (
                "I couldn't connect to the AI model. "
                "Please make sure Ollama is running."
            )

    # ---------------------------------------------------------
    # Main chatbot response
    # ---------------------------------------------------------

    def get_response(self, user_input):

        if not user_input:

            return "Please enter a message."

        # -----------------------------------------------------
        # 1. Check predefined intents first
        # -----------------------------------------------------

        response, score = (
            self.get_predefined_response(
                user_input
            )
        )

        if response is not None:

            return response

        # -----------------------------------------------------
        # 2. Check saved memory
        # -----------------------------------------------------

        remembered_answer = (
            self.find_memory(
                user_input
            )
        )

        if remembered_answer is not None:

            return remembered_answer

        # -----------------------------------------------------
        # 3. Ask Ollama
        # -----------------------------------------------------

        answer = self.ask_ollama(
            user_input
        )

        # -----------------------------------------------------
        # 4. Save new AI answer
        # -----------------------------------------------------

        if answer:

            self.save_memory(
                user_input,
                answer
            )

        return answer