import os
import requests
from dotenv import load_dotenv

# Load the variables from .env into your environment
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    raise ValueError("Missing GROQ_API_KEY! Check your .env file.")

URL = "https://api.groq.com/openai/v1/chat/completions"

# 1. Headers: Your VIP pass + telling the server we are sending JSON
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 2. Payload (Body): The data we are sending in the POST request
payload = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {"role": "user", "content": "Explain what an API header is in one short sentence."}
    ]
}

try:
    response = requests.post(URL, headers=headers, json=payload, timeout=15)
    response.raise_for_status()
    
    data = response.json()
    reply = data["choices"][0]["message"]["content"]
    print(f"\nAPI Response:\n{reply}\n")

except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
    if e.response is not None:
        print(f"Server message: {e.response.text}")


