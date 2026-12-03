
import csv
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent

# Load API key from the project root .env file
env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

# Initialize the Groq model
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

SYSTEM = """
ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80 each.
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise a delivery time or place.
If it isn't in FACTS, say "I'll check with the owner."
Work out totals carefully.

FORMAT:
Under 50 words, friendly, English or Telugu matching the customer.
"""

# Create the prompt and chain
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])

chain = prompt | llm | StrOutputParser()

# Conversation history
history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer


# Test the conversation
if __name__ == "__main__":
    print("Welcome to Sweet Crumbs Home Bakery!")
    print(ask("Hi, I'm Ravi. Do you make eggless cakes?"))
    print(ask("What's my name?"))

    # CSV testing
    
    def run_tests():
        test_cases = [
            {"question": "Do you make eggless cakes?", "must_include": "eggless"},
            {"question": "Can I order a cake for this evening?", "must_include": "24"},
            {"question": "What is the price of one plum cake?", "must_include": "500"},
            {"question": "How much do 6 cupcakes cost?", "must_include": "480"},
            {"question": "Can you deliver to Kakinada?", "must_include": "check with the owner"},
        ]

        passed = 0

        for row in test_cases:
            answer = chain.invoke({
                "history": [],
                "question": row["question"]
            })

            ok = row["must_include"].lower() in answer.lower()
            passed += ok

            print(
                "PASS" if ok else "FAIL",
                "|",
                row["question"],
                "->",
                answer[:70]
            )

        print(f"\n{passed}/{len(test_cases)} tests passed")


    run_tests()

    # Agent demonstration
    agent = create_agent(
        model=llm,
        tools=[],
        system_prompt=SYSTEM
    )

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": "Do you make eggless cakes?"
            }
        ]
    })

    print("\nAgent response:")
    print(result["messages"][-1].content)
