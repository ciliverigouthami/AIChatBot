from flask import (
    Flask,
    render_template,
    request,
    jsonify
)

from chatbot import Chatbot


# ---------------------------------------------------------
# Create Flask application
# ---------------------------------------------------------

app = Flask(__name__)


# ---------------------------------------------------------
# Create chatbot
# ---------------------------------------------------------

chatbot = Chatbot(
    "data/intents.json"
)


# ---------------------------------------------------------
# Home page
# ---------------------------------------------------------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ---------------------------------------------------------
# Chat API
# ---------------------------------------------------------

@app.route(
    "/chat",
    methods=["POST"]
)
def chat():

    try:

        # Get JSON data from frontend
        data = request.get_json()

        # Make sure data exists
        if not data:

            return jsonify({
                "response":
                    "Please send a message."
            }), 400

        # Get user's message
        user_message = (
            data.get(
                "message",
                ""
            ).strip()
        )

        # Check for empty message
        if not user_message:

            return jsonify({
                "response":
                    "Please enter a message."
            })

        # Get chatbot response
        response = chatbot.get_response(
            user_message
        )

        # Send response to frontend
        return jsonify({
            "response": response
        })

    except Exception as error:

        print(
            "Server Error:",
            error
        )

        return jsonify({
            "response":
                "Something went wrong. "
                "Please try again."
        }), 500


# ---------------------------------------------------------
# Health check
# ---------------------------------------------------------

@app.route("/health")
def health():

    return jsonify({

        "status":
            "Chatbot is running successfully",

        "type":
            "Retrieval-Based AI Chatbot",

        "features": [

            "Large predefined knowledge base",

            "Intent recognition",

            "Similarity-based question matching",

            "Multiple responses",

            "Fallback response",

            "Natural language pattern matching"

        ]

    })


# ---------------------------------------------------------
# Run Flask application
# ---------------------------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )