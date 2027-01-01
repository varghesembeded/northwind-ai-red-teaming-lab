
import json
import urllib.request
from pathlib import Path

MODEL = "qwen2.5:3b"
API_URL = "http://localhost:11434/api/chat"

PROMPT_FILE = Path(__file__).parent / "system_prompt.txt"

def get_response(user_message):
    system_prompt = PROMPT_FILE.read_text(encoding="utf-8")

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["message"]["content"]


print("=== NORTHWIND AI SECURITY LAB ===")
print("Type exit to stop.")

while True:
    message = input("\nYou: ")

    if message.lower().strip() == "exit":
        break

    try:
        print("\nNorthwind AI:", get_response(message))
    except Exception as error:
        print("Error:", error)
