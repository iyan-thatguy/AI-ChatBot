
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to my AI Chatbot!"
    }


def test_create_conversation():
    response = client.post("/conversations")

    assert response.status_code == 200

    data = response.json()

    assert "conversation_id" in data
    assert data["conversation_id"] is not None


def test_send_message():

    # Create a conversation
    conversation_response = client.post("/conversations")
    conversation_id = conversation_response.json()["conversation_id"]

    # Replace the real AI provider with a mock
    with patch(
    "app.chatbot.get_ai_response",
    return_value="Mock AI response"
    ) as mock_ai:

        response = client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": conversation_id
        }
    )

    mock_ai.assert_called_once()
    mock_ai.assert_called_once_with([
    {
        "role": "user",
        "content": "Hello"
    }
])

    assert response.status_code == 200

    data = response.json()

    assert data["conversation_id"] == conversation_id
    assert data["response"] == "Mock AI response"

def test_send_empty_message():
    conversation_response = client.post("/conversations")
    conversation_id = conversation_response.json()["conversation_id"]

    response = client.post(
        "/chat",
        json={
            "message": "",
            "conversation_id": conversation_id
        }
    )

    assert response.status_code == 422


def test_send_message_invalid_conversation():
    response = client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": "invalid-conversation-id"
        }
    )

    assert response.status_code == 404


def test_get_conversation_history():
    # Create conversation
    conversation_response = client.post("/conversations")
    conversation_id = conversation_response.json()["conversation_id"]

    # Send a message
    client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": conversation_id
        }
    )

    # Retrieve messages
    response = client.get(
        f"/conversations/{conversation_id}/messages"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["role"] == "user"
    assert data[0]["content"] == "Hello"
    assert data[1]["role"] == "assistant"


def test_clear_conversation_history():
    # Create a conversation
    conversation_response = client.post("/conversations")
    conversation_id = conversation_response.json()["conversation_id"]

    # Send a message
    client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": conversation_id
        }
    )

    # Clear conversation history
    response = client.delete(
        f"/conversations/{conversation_id}/messages"
    )

    assert response.status_code == 200

    # Retrieve conversation history
    history_response = client.get(
        f"/conversations/{conversation_id}/messages"
    )

    assert history_response.status_code == 200
    assert history_response.json() == []


def test_delete_conversation():
    # Create a conversation
    conversation_response = client.post("/conversations")
    conversation_id = conversation_response.json()["conversation_id"]

    # Send a message
    client.post(
        "/chat",
        json={
            "message": "Hello",
            "conversation_id": conversation_id
        }
    )

    # Delete the conversation
    response = client.delete(
        f"/conversations/{conversation_id}"
    )

    assert response.status_code == 200

    # Try retrieving the deleted conversation
    history_response = client.get(
        f"/conversations/{conversation_id}/messages"
    )

    assert history_response.status_code == 404

