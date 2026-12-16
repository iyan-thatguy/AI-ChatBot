
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def get_ai_response(messages):

    if not messages:
        return "Hello! How can I help you?"

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a friendly and helpful AI chatbot. Give clear and useful answers."
                },
                *messages
            ],
            temperature=0.7,
            max_completion_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"Groq API Error: {e}")
        return "Sorry, I'm having trouble generating a response right now."
