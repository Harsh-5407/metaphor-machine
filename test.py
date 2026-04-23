import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

print(f"API Key found: {API_KEY[:15]}..." if API_KEY else "NO API KEY FOUND!")

url = "https://api.groq.com/openai/v1/chat/completions"
headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
data = {
    "model": "llama-3.3-70b-versatile",
    "messages": [{"role": "user", "content": "Say working"}],
    "max_tokens": 10
}

response = requests.post(url, headers=headers, json=data)
print(f"Status: {response.status_code}")
print(response.text)