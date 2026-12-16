
import uuid

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.models import (
    ChatRequest,
    ChatResponse,
    ConversationResponse,
    MessageResponse
)

from app.chatbot import get_response

from app.database import (
    get_messages,
    get_all_conversations,
    create_conversation,
    conversation_exists,
    create_chat_history_table,
    create_conversations_table,
    clear_conversation,
    delete_conversation
)


app = FastAPI(title="My Python Chatbot")

# Frontend
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/chat-ui")
def chat_ui():
    return FileResponse("static/index.html")


# Initialize database tables
create_chat_history_table()
create_conversations_table()


@app.get("/")
def home():
    return {"message": "Welcome to my AI Chatbot!"}


@app.post("/conversations", response_model=ConversationResponse)
def create_new_conversation():
    conversation_id = str(uuid.uuid4())

    create_conversation(conversation_id)

    return {"conversation_id": conversation_id}


@app.get(
    "/conversations/{conversation_id}/messages",
    response_model=list[MessageResponse]
)
def conversation_history(conversation_id: str):

    if not conversation_exists(conversation_id):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    records = get_messages(conversation_id)

    return [
        {
            "role": record[2],
            "content": record[3],
            "created_at": str(record[4])
        }
        for record in records
    ]


@app.get("/conversations")
def list_conversations():
    records = get_all_conversations()

    return [
        {
            "conversation_id": record[0],
            "created_at": str(record[1]),
            "title": record[2] or "New Chat"
        }
        for record in records
    ]


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Enter a valid message"
        )

    if not conversation_exists(request.conversation_id):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    chatbot_response = get_response(
        request.message,
        request.conversation_id
    )

    return {
        "response": chatbot_response,
        "conversation_id": request.conversation_id
    }

@app.delete("/conversations/{conversation_id}/messages")
def clear_chat_history(conversation_id: str):

    if not conversation_exists(conversation_id):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    clear_conversation(conversation_id)

    return {
        "message": "Conversation history cleared successfully"
    }

@app.delete("/conversations/{conversation_id}")
def remove_conversation(conversation_id: str):

    if not conversation_exists(conversation_id):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    delete_conversation(conversation_id)

    return {
        "message": "Conversation deleted successfully"
    }