
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Load API key from the main repository folder
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True)

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Check the .env file in the main folder."
    )

client = Groq(api_key=API_KEY)
MODEL = "openai/gpt-oss-20b"

# Sweet Crumbs bakery information
SYSTEM = """
ROLE: You are the assistant for Sweet Crumbs Home Bakery.

FACTS:
- We bake to order.
- Orders need 24 hours' notice.
- All cakes have eggless versions.
- Plum cake Rs 500.
- Chocolate cake Rs 650.
- Cupcake Rs 80.

RULES:
- Never promise a delivery time.
- If the answer isn't in FACTS, say
  "I'll check with the owner."

FORMAT:
- Under 50 words.
- Friendly tone.
- Reply in English or Telugu matching the customer.
"""


def ask_ai(messages, temperature=0.2):
    """Send messages to Groq and return the answer and token usage."""

    response = client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=messages
    )

    answer = response.choices[0].message.content

    print("\nAI Response:")
    print(answer)

    print("\nToken Usage:")
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Completion tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)

    return response


# EXPERIMENT 1: Temperature comparison
def temperature_test():
    print("\n--- EXPERIMENT 1: TEMPERATURE COMPARISON ---")

    for temperature in [0.2, 1.2]:
        print(f"\nTemperature: {temperature}")

        for attempt in range(1, 4):
            print(f"\nAttempt {attempt}")

            ask_ai(
                [
                    {
                        "role": "system",
                        "content": "You are a creative marketing assistant."
                    },
                    {
                        "role": "user",
                        "content": "Write a tagline for Sweet Crumbs."
                    }
                ],
                temperature
            )


# EXPERIMENT 2: Hallucination test
def hallucination_test():
    print("\n--- EXPERIMENT 2: HALLUCINATION TEST ---")

    ask_ai(
        [
            {
                "role": "system",
                "content": "You are an assistant for Sweet Crumbs Home Bakery."
            },
            {
                "role": "user",
                "content": "Do you deliver to Kakinada?"
            }
        ],
        temperature=0.7
    )


# EXPERIMENT 3: Memory test
def memory_test():
    print("\n--- EXPERIMENT 3: MEMORY TEST ---")

    print("\nPart A: Separate API calls")

    ask_ai([
        {"role": "user", "content": "My name is Ravi."}
    ])

    ask_ai([
        {"role": "user", "content": "What is my name?"}
    ])

    print("\nPart B: Conversation history included")

    messages = [
        {"role": "user", "content": "My name is Ravi."},
        {
            "role": "assistant",
            "content": "Nice to meet you, Ravi!"
        },
        {"role": "user", "content": "What is my name?"}
    ]

    ask_ai(messages)


# EXPERIMENT 4: English vs Telugu token comparison
def token_test():
    print("\n--- EXPERIMENT 4: TOKEN COMPARISON ---")

    questions = [
        "What is the price of a chocolate cake?",
        "చాక్లెట్ కేక్ ధర ఎంత?"
    ]

    for question in questions:
        print("\nCustomer Question:", question)

        response = ask_ai(
            [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": question}
            ]
        )

        print("Prompt tokens:", response.usage.prompt_tokens)


# EXPERIMENT 5: Business AI assistant
def business_test():
    print("\n--- EXPERIMENT 5: BUSINESS AI ASSISTANT ---")

    my_system = """
    ROLE: You are an assistant for Sweet Crumbs Home Bakery.

    FACTS:
    1. We bake cakes to order.
    2. Orders need 24 hours' notice.
    3. Eggless versions are available for all cakes.
    4. Plum cake costs Rs 500.
    5. Chocolate cake costs Rs 650.

    RULES:
    1. Never invent prices or services.
    2. Never promise a delivery time.
    3. If information is unavailable, say
       "I'll check with the owner."

    FORMAT:
    Be friendly and answer in the customer's language.
    """

    questions = [
        "What cakes do you sell?",
        "What is the price of a chocolate cake?",
        "Can I get an eggless cake today evening?"
    ]

    for question in questions:
        print("\nCustomer:", question)

        ask_ai(
            [
                {"role": "system", "content": my_system},
                {"role": "user", "content": question}
            ]
        )


# MAIN MENU
def main():
    while True:
        print("\n================================")
        print("   SWEET CRUMBS AI CHATBOT")
        print("================================")
        print("1. Temperature Comparison")
        print("2. Hallucination Test")
        print("3. Memory Test")
        print("4. Token Comparison")
        print("5. Business AI Assistant")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            temperature_test()
        elif choice == "2":
            hallucination_test()
        elif choice == "3":
            memory_test()
        elif choice == "4":
            token_test()
        elif choice == "5":
            business_test()
        elif choice == "6":
            print("Thank you for using Sweet Crumbs AI!")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
