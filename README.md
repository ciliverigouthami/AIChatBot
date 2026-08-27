# AI Smart Chatbot - Task 4

## Project Description

This project is an AI-powered hybrid chatbot developed for Task 4.

The chatbot combines two approaches:

1. Retrieval-based predefined responses.
2. Generative AI responses using the OpenAI API.

When a user asks a question that matches a predefined pattern, the chatbot provides an instant predefined response.

When the question does not match the predefined patterns, the chatbot sends the question to a generative AI model and returns an AI-generated response.

---

## Technologies Used

- Python
- Flask
- OpenAI API
- HTML
- CSS
- JavaScript
- JSON
- python-dotenv

---

## Main Features

- AI-powered chatbot
- Predefined input patterns
- Generative AI fallback
- Instant predefined responses
- Natural AI-generated responses
- Interactive web interface
- Suggested questions
- Typing animation
- Mobile responsive design
- Error handling
- Automated tests
- Secure API-key storage using environment variables

---

## Project Structure

AI_Chatbot_Task4/

├── app.py
├── chatbot.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── data/
│   └── intents.json
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── tests/
    └── test_chatbot.py

---

## How the Chatbot Works

User
↓
Web Interface
↓
Flask Backend
↓
Predefined Pattern Matching
↓
Good Match?
↓
YES → Predefined Response
↓
NO
↓
OpenAI Generative AI
↓
AI Response
↓
User

---

## Step 1 - Create Virtual Environment

Open the terminal in the project folder.

Run:

python -m venv venv

---

## Step 2 - Activate Virtual Environment

Windows:

venv\Scripts\activate

---

## Step 3 - Install Dependencies

pip install -r requirements.txt

---

## Step 4 - Configure API Key

Create a file named:

.env

Add:

OPENAI_API_KEY=YOUR_API_KEY_HERE

Replace YOUR_API_KEY_HERE with your actual OpenAI API key.

Do not upload the .env file to GitHub.

---

## Step 5 - Run the Application

python app.py

---

## Step 6 - Open the Website

Open:

http://127.0.0.1:5000

---

## Testing

Run:

python -m unittest tests/test_chatbot.py

The tests verify the predefined chatbot functionality.

---

## Example Questions

The chatbot can answer predefined questions such as:

- Hello
- What courses are available?
- Tell me about AIML
- What are the fees?
- Are internships available?
- What is Python?
- What is machine learning?

It can also use generative AI for questions outside the predefined patterns.

Examples:

- What is artificial intelligence?
- Explain neural networks.
- What is deep learning?
- Explain recursion with an example.
- What is cloud computing?
- Explain DBMS.
- What is an operating system?
- Explain computer networks.
- What is data science?

---

## Task 4 Requirements

### 1. Design an AI-powered chatbot

Completed using a hybrid retrieval-based and generative AI architecture.

### 2. Enable instant responses

Completed using Flask and JavaScript.

### 3. Train the chatbot with predefined input patterns

Completed using data/intents.json.

### 4. Integrate the chatbot with the website

Completed using HTML, CSS and JavaScript.

### 5. Optimize and test the chatbot

Completed using:

- Similarity matching
- Confidence threshold
- Predefined responses
- Generative AI fallback
- Error handling
- Automated tests

---

## Security

The OpenAI API key is stored in the .env file.

The .env file is excluded from GitHub using .gitignore.

Never publish the API key publicly.

---

## Future Improvements

- Chat history
- User login
- Database integration
- Voice input
- Voice output
- Multilingual chatbot
- Admin dashboard
- File upload
- Website deployment
- Web search integration