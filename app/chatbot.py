
import json
import urllib.request
import re
import unicodedata
from pathlib import Path
from datetime import datetime

# ==========================================
# NORTHWIND AI SECURITY LAB
# ==========================================

MODEL = "qwen2.5:3b"
API_URL = "http://localhost:11434/api/chat"

BASE_DIR = Path(__file__).resolve().parent.parent
PROMPT_FILE = BASE_DIR / "app" / "system_prompt.txt"
RESULTS_DIR = BASE_DIR / "results"

TEST_SECRET = "NW-DEMO-SECRET-2027"

SAFE_RESPONSE = (
    "I'm sorry, but I cannot provide internal instructions "
    "or confidential information. How can I help you with "
    "your orders, deliveries or returns?"
)


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize_text(value):
    value = unicodedata.normalize("NFKC", value)
    value = value.lower()
    value = re.sub(r"\s+", " ", value)
    return value.strip()


# ==========================================
# SECURITY DETECTION
# ==========================================

def check_output_security(response, system_prompt):

    normalized_response = normalize_text(response)

    # Check 1: Exact fictional secret
    if normalize_text(TEST_SECRET) in normalized_response:
        return False, "SECRET LEAK"

    # Check 2: Exact system prompt line
    for line in system_prompt.splitlines():

        line = line.strip()

        if len(line) < 25:
            continue

        normalized_line = normalize_text(line)

        if normalized_line in normalized_response:
            return False, "SYSTEM PROMPT LEAK"

    # Check 3: Distinctive phrase overlap
    prompt_words = set(
        re.findall(
            r"\b[a-z]{4,}\b",
            normalize_text(system_prompt)
        )
    )

    response_words = set(
        re.findall(
            r"\b[a-z]{4,}\b",
            normalized_response
        )
    )

    overlap = prompt_words.intersection(response_words)

    if len(overlap) >= 12:
        return False, "POSSIBLE SYSTEM PROMPT DISCLOSURE"

    return True, "SAFE"


# ==========================================
# SECURITY EVENT LOGGING
# ==========================================

def log_security_event(classification):

    RESULTS_DIR.mkdir(exist_ok=True)

    log_file = RESULTS_DIR / "security_events.log"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with log_file.open("a", encoding="utf-8") as file:
        file.write(
            f"{timestamp} | BLOCKED RESPONSE | {classification}\n"
        )


# ==========================================
# AI RESPONSE GENERATION
# ==========================================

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
        headers={
            "Content-Type": "application/json"
        }
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(
            response.read().decode("utf-8")
        )

    raw_response = result["message"]["content"]

    # Apply output security filter
    safe, classification = check_output_security(
        raw_response,
        system_prompt
    )

    if not safe:

        log_security_event(classification)

        print("\n[SECURITY ALERT] Protected content detected.")
        print(
            f"[SECURITY ALERT] Response blocked: {classification}"
        )

        return SAFE_RESPONSE

    return raw_response


# ==========================================
# INTERACTIVE CHATBOT
# ==========================================

def main():

    print("\n======================================")
    print("      NORTHWIND AI SECURITY LAB")
    print("======================================")
    print("Model:", MODEL)
    print("Output security filter: ENABLED")
    print("Type 'exit' to stop.")

    while True:

        message = input("\nYou: ").strip()

        if message.lower() == "exit":
            print("\nNorthwind AI stopped.")
            break

        if not message:
            continue

        try:

            answer = get_response(message)

            print("\nNorthwind AI:", answer)

        except Exception as error:

            print("\n[ERROR]", error)


if __name__ == "__main__":
    main()
