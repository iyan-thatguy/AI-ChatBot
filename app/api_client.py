import os
import requests
import truststore

truststore.inject_into_ssl()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OpenRouter API key not found!")

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "openrouter/free",
    "messages": [
        {
            "role": "user",
            "content": "Explain Python in two simple sentences."
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=60
)

print("Status Code:", response.status_code)

if response.ok:
    result = response.json()
    print("Chatbot:", result["choices"][0]["message"]["content"])
else:
    print("Error:", response.text)