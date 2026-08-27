# 🤖 AI Smart Chatbot - Task 4

## 📌 Project Description

This project is an **AI-powered hybrid chatbot** developed as part of **Task 4**.

The chatbot combines two approaches:

1. **Retrieval-based chatbot** – provides predefined responses for recognized questions and patterns.
2. **Generative AI chatbot** – uses the OpenAI API to generate responses when a user's question does not match the predefined patterns.

This hybrid approach allows the chatbot to provide **fast responses for common questions** while also handling **new and general questions using Generative AI**.

---

## 🎯 Project Objective

The main objective of this project is to develop an interactive AI chatbot that can:

* Understand predefined user queries.
* Provide instant responses.
* Handle questions outside the predefined patterns.
* Generate natural-language responses using AI.
* Provide an interactive web-based chatbot interface.

---

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **OpenAI API**
* **HTML5**
* **CSS3**
* **JavaScript**
* **JSON**
* **python-dotenv**
* **unittest**

---

## ✨ Main Features

* 🤖 AI-powered chatbot
* 🔍 Predefined input pattern matching
* ⚡ Instant predefined responses
* 🧠 Generative AI fallback
* 💬 Natural AI-generated responses
* 🌐 Interactive web interface
* 💡 Suggested questions
* ⌨️ Typing animation
* 📱 Mobile-responsive design
* ⚠️ Error handling
* 🧪 Automated testing
* 🔐 Secure API-key management using environment variables

---

## 📁 Project Structure

```text
AI_Chatbot_Task4/
│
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
```

> **Note:** The `.env` file contains the API key and should never be uploaded to GitHub.

---

## ⚙️ How the Chatbot Works

```text
User
  ↓
Web Interface
  ↓
Flask Backend
  ↓
Predefined Pattern Matching
  ↓
Does the question match?
  ↓
 ┌───────────────┐
 │               │
YES             NO
 │               │
 ↓               ↓
Predefined      OpenAI
Response        Generative AI
 │               │
 └───────┬───────┘
         ↓
      AI Response
         ↓
        User
```

### Working Process

When a user enters a message:

1. The message is received through the web interface.
2. Flask sends the message to the chatbot.
3. The chatbot checks the predefined patterns stored in `data/intents.json`.
4. If a suitable pattern is found, the predefined response is returned immediately.
5. If no suitable pattern is found, the question is sent to the OpenAI API.
6. The generated AI response is returned to the user.
7. The response is displayed in the chatbot interface.

---

# 🚀 Installation and Setup

## Step 1 - Create a Virtual Environment

Open the terminal in the project folder and run:

```bash
python -m venv venv
```

---

## Step 2 - Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

---

## Step 3 - Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

---

## Step 4 - Configure the API Key

Create a file named:

```text
.env
```

Add your OpenAI API key:

```text
OPENAI_API_KEY=YOUR_API_KEY_HERE
```

Replace `YOUR_API_KEY_HERE` with your actual API key.

### 🔐 Important Security Note

Never upload your `.env` file or API key to GitHub.

The `.env` file should be included in `.gitignore`.

---

## Step 5 - Run the Application

Run:

```bash
python app.py
```

If the application starts successfully, Flask will provide a local URL.

---

## Step 6 - Open the Website

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The chatbot interface should now be available.

---

# 🧪 Testing

The project includes automated tests for the chatbot.

Run:

```bash
python -m unittest tests/test_chatbot.py
```

The tests verify the predefined chatbot functionality and help ensure that the chatbot behaves as expected.

---

# 💬 Example Questions

The chatbot can respond to predefined questions such as:

* Hello
* What courses are available?
* Tell me about AIML
* What are the fees?
* Are internships available?
* What is Python?
* What is machine learning?

It can also use Generative AI for questions outside the predefined patterns.

### Generative AI Examples

* What is artificial intelligence?
* Explain neural networks.
* What is deep learning?
* Explain recursion with an example.
* What is cloud computing?
* Explain DBMS.
* What is an operating system?
* Explain computer networks.
* What is data science?

---

# ✅ Task 4 Requirements

## 1. Design an AI-Powered Chatbot

**Status: Completed ✅**

Implemented using a hybrid architecture combining predefined responses and Generative AI.

---

## 2. Enable Instant Responses

**Status: Completed ✅**

Predefined questions receive responses without requiring Generative AI processing.

---

## 3. Train the Chatbot with Predefined Input Patterns

**Status: Completed ✅**

Predefined patterns and responses are stored in:

```text
data/intents.json
```

---

## 4. Integrate the Chatbot with a Website

**Status: Completed ✅**

The chatbot is integrated into a web interface using:

* HTML
* CSS
* JavaScript
* Flask

---

## 5. Optimize and Test the Chatbot

**Status: Completed ✅**

The project includes:

* Pattern matching
* Similarity matching
* Confidence threshold
* Predefined responses
* Generative AI fallback
* Error handling
* Automated testing

---

# 🔐 Security

The OpenAI API key is stored securely using an environment variable.

The API key is placed inside:

```text
.env
```

The `.env` file should be excluded from GitHub using:

```text
.gitignore
```

### ⚠️ Never publish your API key publicly.

If an API key is accidentally uploaded to GitHub, it should be revoked and replaced immediately.

---

# 🔮 Future Improvements

The chatbot can be enhanced in the future with:

* 💬 Chat history
* 👤 User authentication
* 🗄️ Database integration
* 🎤 Voice input
* 🔊 Voice output
* 🌍 Multilingual support
* 👨‍💼 Admin dashboard
* 📎 File upload
* ☁️ Website deployment
* 🔎 Web search integration

---

# 📊 Project Status

**Task 4: Completed ✅**

The project successfully implements a hybrid chatbot architecture with predefined responses, Generative AI fallback, web integration, error handling, and automated testing.

---

# 👩‍💻 Author

**Ciliveri Gouthami**

AI & Machine Learning Student

---

## ⭐ Acknowledgement

This project was developed as part of an AI chatbot development task to demonstrate the practical implementation of **Python, Flask, Natural Language Processing concepts, and Generative AI**.
