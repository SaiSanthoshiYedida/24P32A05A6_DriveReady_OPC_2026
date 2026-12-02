
import os
import json
import functools
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq, RateLimitError, APIConnectionError

# Load API key from the main project folder
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found in the main project folder.")

client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-20b"

# Business menu
MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

# System prompt
SYSTEM = f"""ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Menu with prices in rupees: {json.dumps(MENU)}
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise a delivery time.
If information is not in FACTS, say "I'll check with the owner."
Remember the customer's name and order during the chat.

FORMAT:
Under 50 words.
Friendly tone.
Reply in English or Telugu matching the customer.
"""

# Decorator to log function calls
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[log] {func.__name__}{args} -> {result!r}")
        return result
    return wrapper


# Price calculation function
@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total price in rupees for the given menu item."""
    item = item.lower().strip()

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return MENU[item] * qty


# Conversation memory
history = [
    {"role": "system", "content": SYSTEM}
]

MAX_TURNS = 8


def chat(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})

    # Keep system prompt and recent conversation messages
    recent = [history[0]] + history[1:][-MAX_TURNS:]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=recent,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:
        reply = "We're a little busy. Please try again in a minute."

    except APIConnectionError:
        reply = "I can't reach the server right now. Please try again shortly."

    except Exception as error:
        print("Error:", error)
        reply = "Sorry, something went wrong. Please try again."

    history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# Main program
if __name__ == "__main__":

    try:
        print("Total for 6 cupcakes:", get_price("cupcake", 6))

        print("\nWelcome to Sweet Crumbs Home Bakery!")
        print("Type 'bye' to exit.\n")

        while True:
            text = input("You: ")

            if text.lower().strip() in ("bye", "exit", "quit"):
                print("Bot: Thank you for visiting Sweet Crumbs!")
                break

            if not text.strip():
                continue

            print("Bot:", chat(text))

    except KeyboardInterrupt:
        print("\nBot: Thank you for visiting Sweet Crumbs!")

    except Exception as error:
        print("Program error:", error)
