# AI Chatbot

A browser-based AI chatbot built using **Python, FastAPI, and the Groq API**. The application generates AI-powered responses, manages multiple conversations, and stores chat history using SQLite.

**Live Demo:** https://ai-chatbot-i0wd.onrender.com/chat-ui

**GitHub Repository:** https://github.com/iyan-thatguy/AI-ChatBot

## Features

- Create and manage multiple conversations
- Send messages and receive AI-generated responses
- Maintain conversation history using SQLite
- Retrieve and switch between previous conversations
- Clear chat history or delete conversations
- Context-aware responses using previous messages
- Input validation and error handling
- Automated API testing using Pytest
- Mocked AI provider during testing

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| AI Integration | Groq API (GPT-OSS 20B) |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Data Validation | Pydantic |
| Testing | Pytest, unittest.mock |
| Version Control | Git, GitHub |
| Deployment | Render |

## Application Architecture

The application follows a modular structure, separating API endpoints, chatbot logic, AI integration, and database operations.

```text
User
  |
  v
Web Interface (HTML, CSS, JavaScript)
  |
  v
FastAPI Application
  |
  v
Chatbot Logic
  |
  +------> SQLite Database
  |        (Conversation History)
  |
  v
Groq API
  |
  v
AI-Generated Response
  |
  v
Web Interface
```

## Project Structure

```text
AI_Chatbot/
|
|-- app/
|   |-- providers/
|   |   |-- ai_provider.py
|   |
|   |-- main.py
|   |-- chatbot.py
|   |-- database.py
|   |-- models.py
|   |-- api_client.py
|
|-- static/
|   |-- index.html
|
|-- tests/
|   |-- test_main.py
|
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/iyan-thatguy/AI-ChatBot.git
cd AI-ChatBot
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

Replace the placeholder with your own Groq API key.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Start the application

```bash
python -m uvicorn app.main:app --reload
```

### 5. Access the application

- Chat Interface: http://127.0.0.1:8000/chat-ui
- API Documentation: http://127.0.0.1:8000/docs

## Running Tests

Execute the automated test suite:

```bash
python -m pytest -v -p no:anyio
```

The AI provider is mocked in relevant tests to avoid unnecessary external API calls.

## Deployment

The application is deployed on **Render**.

Live application: https://ai-chatbot-i0wd.onrender.com/chat-ui

The Groq API key is configured as an environment variable in the deployment environment rather than being stored in the source code.

**Note:** The free Render service uses an ephemeral filesystem. SQLite conversation data may not persist across restarts or redeployments.

## Future Improvements

- Integrate persistent cloud database storage
- Improve application logging and monitoring
- Add user authentication and authorization
- Enhance chatbot response handling and user experience
- Improve automated test coverage

## Author

**Md Iyan**

[GitHub Profile](https://github.com/iyan-thatguy)
## Application Preview

![AI Chatbot Demo](screenshots/chatbot-demo.png)

**Live Demo:** https://ai-chatbot-i0wd.onrender.com/chat-ui