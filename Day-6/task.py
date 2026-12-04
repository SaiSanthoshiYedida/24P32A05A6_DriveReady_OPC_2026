
import os
import json
import csv
from pathlib import Path
from datetime import datetime
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

from langgraph.graph import StateGraph, START, END


# ==========================================================
# 1. LOAD GROQ API KEY
# ==========================================================

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

if not os.getenv("GROQ_API_KEY"):
    raise ValueError(
        "GROQ_API_KEY is missing. Please add it to the project .env file."
    )

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)

print("Groq LLM loaded successfully!")


# ==========================================================
# 2. BAKERY INFORMATION
# ==========================================================

MENU = {
    "chocolate cake": 650,
    "plum cake": 500,
    "vanilla cake": 550,
    "black forest cake": 700,
    "cupcake": 80,
    "cupcakes": 80,
    "donut": 100,
    "donuts": 100
}

BAKERY_OPEN = "9 AM"
BAKERY_CLOSE = "9 PM"

FAQS = [
    {
        "question": "Do you make eggless cakes?",
        "answer": "Yes, we make eggless cakes."
    },
    {
        "question": "Can I order a cake for this evening?",
        "answer": "Please place cake orders at least 24 hours in advance."
    },
    {
        "question": "How much do 6 cupcakes cost?",
        "answer": "6 cupcakes cost 480 rupees."
    },
    {
        "question": "Can you deliver to Kakinada?",
        "answer": "Please check delivery availability with the owner."
    },
    {
        "question": "Do you sell donuts?",
        "answer": "Donuts are not currently on our menu."
    }
]


# ==========================================================
# 3. BAKERY TOOLS
# ==========================================================

@tool
def get_price(item: str) -> str:
    """Get the price of a bakery item from the menu."""

    item = item.lower().strip()

    if item in MENU:
        return f"The price of {item} is Rs. {MENU[item]}."

    for menu_item, price in MENU.items():
        if menu_item in item:
            return f"The price of {menu_item} is Rs. {price}."

    return "Price not available. I'll check with the owner."


@tool
def is_open() -> str:
    """Get the bakery opening and closing time."""

    return f"Sweet Crumbs is open from {BAKERY_OPEN} to {BAKERY_CLOSE}."


@tool
def search_faq(question: str) -> str:
    """Search the bakery FAQ for customer questions."""

    question = question.lower()

    for faq in FAQS:
        faq_question = faq["question"].lower()

        if any(
            word in question
            for word in faq_question.split()
            if len(word) > 3
        ):
            return faq["answer"]

    if "eggless" in question or "egg" in question:
        return "Yes, we make eggless cakes."

    if "delivery" in question or "deliver" in question:
        return "Please check delivery availability with the owner."

    if "evening" in question or "today" in question:
        return "Please place cake orders at least 24 hours in advance."

    return "I'll check with the owner."


@tool
def log_order(name: str, item: str, qty: int, date: str) -> str:
    """Save a confirmed bakery order to orders.csv."""

    order_file = ROOT / "Day-6" / "orders.csv"

    file_exists = order_file.exists()

    with open(
        order_file,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(
                ["Customer Name", "Item", "Quantity", "Date", "Created At"]
            )

        writer.writerow(
            [
                name,
                item,
                qty,
                date,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ]
        )

    return (
        f"Order saved successfully for {name}: "
        f"{qty} {item} for {date}."
    )


# ==========================================================
# 4. LANGGRAPH STATE
# ==========================================================

class BakeryState(TypedDict):
    message: str
    intent: str
    reply: str


# ==========================================================
# 5. INTENT MODEL
# ==========================================================

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description=(
            "order = customer clearly wants to buy or book a cake; "
            "faq = asks about prices, timings, policies or bakery details; "
            "other = greeting or unrelated message"
        )
    )


# ==========================================================
# 6. CLASSIFIER
# ==========================================================

CLASSIFIER_PROMPT = """
You are an intent classifier for Sweet Crumbs bakery.

Classify the customer's message into exactly one intent.

order:
The customer clearly wants to place, book, reserve, or buy a cake order.

faq:
The customer asks about prices, timings, delivery, policies,
ingredients, availability, menu, or bakery information.

other:
Greetings, casual conversation, or unrelated messages.

Return ONLY a JSON object in this exact format:
{"intent": "faq"}

The intent must be one of:
order, faq, other

Do not provide any explanation.
"""


def classify(state: BakeryState) -> dict:
    """Classify the customer message."""

    response = llm.invoke(
        CLASSIFIER_PROMPT
        + "\nCustomer message: "
        + state["message"]
    )

    content = response.content

    if isinstance(content, list):
        content = "".join(
            part.get("text", "")
            for part in content
            if isinstance(part, dict)
        )

    content = content.strip()

    # Remove Markdown code fences if the model adds them.
    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "").strip()

    try:
        data = json.loads(content)
        result = Intent.model_validate(data)
        detected_intent = result.intent

    except Exception:
        # Simple fallback in case the model returns invalid JSON.
        message = state["message"].lower()

        order_words = [
            "order", "book", "buy", "purchase", "reserve",
            "want a cake", "need a cake", "place an order"
        ]

        faq_words = [
            "price", "cost", "how much", "open", "close",
            "deliver", "delivery", "eggless", "menu",
            "available", "timing", "hours", "sell", "do you"
        ]

        if any(word in message for word in order_words):
            detected_intent = "order"

        elif any(word in message for word in faq_words):
            detected_intent = "faq"

        else:
            detected_intent = "other"

    print("Detected Intent:", detected_intent)

    return {"intent": detected_intent}


# ==========================================================
# 7. FAQ AGENT
# ==========================================================

FAQ_PROMPT = """
You are the FAQ assistant for Sweet Crumbs bakery.

Answer customer questions about:
- Menu prices
- Bakery timings
- Delivery
- Bakery policies
- Cake availability

Use the tools get_price, is_open and search_faq when needed.

Never guess prices, timings, delivery policies, or availability.

If the information is missing, say:
"I'll check with the owner."

Keep your answer under 50 words.
Be friendly and helpful.
"""


faq_agent = create_agent(
    model=llm,
    tools=[search_faq, get_price, is_open],
    system_prompt=FAQ_PROMPT
)


# ==========================================================
# 8. ORDER AGENT
# ==========================================================

ORDER_PROMPT = """
You are the cake order assistant for Sweet Crumbs bakery.

Collect these details before saving an order:
1. Customer name
2. Cake or bakery item
3. Quantity
4. Required date

Use get_price to check the item price.

If any detail is missing, ask the customer for that detail.
Do not save an incomplete order.

Before calling log_order, make sure all four details are known.

After saving, read back the order confirmation.

Keep your responses under 60 words.
Be friendly and helpful.
"""


order_agent = create_agent(
    model=llm,
    tools=[get_price, log_order],
    system_prompt=ORDER_PROMPT
)


# ==========================================================
# 9. LANGGRAPH NODES
# ==========================================================

def ask_agent(state: BakeryState) -> dict:
    """Run the appropriate specialized agent."""

    return {"reply": "How can I help you today?"}


def answer_faq(state: BakeryState) -> dict:
    """Answer bakery FAQ questions."""

    result = faq_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["message"]
                }
            ]
        }
    )

    reply = result["messages"][-1].content

    if isinstance(reply, list):
        reply = "".join(
            part.get("text", "")
            for part in reply
            if isinstance(part, dict)
        )

    return {"reply": str(reply)}


def take_order(state: BakeryState) -> dict:
    """Handle bakery order conversations."""

    result = order_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["message"]
                }
            ]
        }
    )

    reply = result["messages"][-1].content

    if isinstance(reply, list):
        reply = "".join(
            part.get("text", "")
            for part in reply
            if isinstance(part, dict)
        )

    return {"reply": str(reply)}


def other(state: BakeryState) -> dict:
    """Handle greetings or unrelated messages."""

    return {
        "reply": (
            "Hello! Welcome to Sweet Crumbs bakery. "
            "I can help you with cake prices, bakery information "
            "and cake orders."
        )
    }


# ==========================================================
# 10. ROUTING FUNCTION
# ==========================================================

def route(state: BakeryState) -> str:
    """Choose the next node based on detected intent."""

    if state["intent"] == "faq":
        return "faq"

    elif state["intent"] == "order":
        return "order"

    else:
        return "other"


# ==========================================================
# 11. BUILD LANGGRAPH WORKFLOW
# ==========================================================

workflow = StateGraph(BakeryState)

workflow.add_node("classify", classify)
workflow.add_node("ask_agent", ask_agent)
workflow.add_node("faq", answer_faq)
workflow.add_node("order", take_order)
workflow.add_node("other", other)

workflow.add_edge(START, "classify")

workflow.add_conditional_edges(
    "classify",
    route,
    {
        "faq": "faq",
        "order": "order",
        "other": "other"
    }
)

workflow.add_edge("faq", END)
workflow.add_edge("order", END)
workflow.add_edge("other", END)

graph = workflow.compile()


# ==========================================================
# 12. DRAW GRAPH
# ==========================================================

def draw_graph():
    print("\n===== SWEET CRUMBS LANGGRAPH WORKFLOW =====\n")

    try:
        print(
            graph.get_graph().draw_mermaid()
        )

    except Exception as error:
        print("Could not draw graph:", error)


# ==========================================================
# 13. AUTOMATED TESTS
# ==========================================================

def run_tests():
    test_messages = [
        "Do you deliver to my area?",
        "How much is a chocolate cake?",
        "I want to order a cake",
        "Hello"
    ]

    print("\n===== DAY 6 AUTOMATED TESTS =====\n")

    for message in test_messages:

        print("\nCustomer:", message)

        initial_state = {
            "message": message,
            "intent": "",
            "reply": ""
        }

        try:
            for step in graph.stream(
                initial_state,
                stream_mode="updates"
            ):
                print("Workflow step:", step)

        except Exception as error:
            print("Test error:", error)


# ==========================================================
# 14. CUSTOMER CHAT
# ==========================================================

def customer_chat():
    print("\n===== SWEET CRUMBS CUSTOMER CHAT =====")
    print("Type 'exit' to stop.\n")

    while True:

        message = input("Customer: ").strip()

        if message.lower() == "exit":
            print("Thank you for visiting Sweet Crumbs!")
            break

        if not message:
            print("Please enter a message.")
            continue

        initial_state = {
            "message": message,
            "intent": "",
            "reply": ""
        }

        try:
            result = graph.invoke(initial_state)

            print("\nBakery Assistant:", result["reply"])
            print()

        except Exception as error:
            print("\nError:", error)
            print()


# ==========================================================
# 15. MAIN MENU
# ==========================================================

if __name__ == "__main__":

    draw_graph()

    while True:

        print("\n===== DAY 6 LANGGRAPH ROUTER =====")
        print("1. Run automated tests")
        print("2. Start customer chat")
        print("3. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            run_tests()

        elif choice == "2":
            customer_chat()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")
