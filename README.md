# AI Chatbot

A browser-based AI chatbot built using Python and FastAPI, integrated with the Groq API for AI-generated responses. It uses SQLite to maintain conversation history and provides a simple web interface for interacting with the chatbot.

## Features

- Create and manage multiple conversations
- Send messages and receive AI-generated responses
- Maintain conversation history using SQLite
- Retrieve previous conversations
- Switch between conversations
- Clear and delete conversations
- Context-aware responses using previous messages
- Input validation and error handling
- Automated API tests using Pytest
- Mocked AI provider during testing

## Technology Stack

- **Backend:** Python, FastAPI
- **AI Integration:** Groq API (GPT-OSS 20B)
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
- **Validation:** Pydantic
- **Testing:** Pytest, unittest.mock

## Project Structure

```text
AI_Chatbot/
├── app/
│   ├── providers/
│   │   └── ai_provider.py
│   ├── main.py
│   ├── chatbot.py
│   ├── database.py
│   ├── models.py
│   └── api_client.py
├── static/
│   └── index.html
├── tests/
│   └── test_main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI_Chatbot
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the Groq API key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your own API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Start the application

```bash
python -m uvicorn app.main:app --reload
```

### 5. Open the chatbot

Visit:

http://127.0.0.1:8000/chat-ui

API documentation:

http://127.0.0.1:8000/docs

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v -p no:anyio
```

The AI provider is mocked in relevant tests to avoid making unnecessary external API calls.

## Future Improvements

- Deploy the application publicly
- Improve logging and monitoring
- Add persistent cloud database storage
- Enhance chatbot response handling and user experience
