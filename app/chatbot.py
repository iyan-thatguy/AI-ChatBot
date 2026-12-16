
from app.providers.ai_provider import get_ai_response
from app.database import save_message, get_messages


def get_response(user_input, conversation_id):

    # Save the user's message
    save_message(conversation_id, "user", user_input)

    # Retrieve conversation history
    chat_history = get_messages(conversation_id)

    # Prepare messages for the response provider
    messages = []

    for record in chat_history:
        messages.append({
            "role": record[2],
            "content": record[3]
        })

    # Generate chatbot response
    bot_response = get_ai_response(messages)

    # Save chatbot response
    save_message(conversation_id, "assistant", bot_response)

    return bot_response
