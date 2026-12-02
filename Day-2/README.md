# Day 2 – Sweet Crumbs Home Bakery Chatbot

## Project Overview
This project builds an interactive AI chatbot for **Sweet Crumbs Home Bakery** using Python and the Groq API.

The chatbot answers customer questions about the bakery menu, prices, eggless cake availability, and order requirements. It also maintains conversation history to remember customer details during a chat session.

## Menu and Pricing

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

## Features

1. **Dynamic System Prompt:** Creates the chatbot instructions using bakery menu details stored in a Python dictionary.
2. **Price Calculator:** Calculates the total price based on the item and quantity.
3. **Decorators:** Uses a custom `@log_call` decorator to log function calls and their results.
4. **Conversation Memory:** Maintains customer messages and assistant replies during the current session.
5. **Conversation Trimming:** Uses `MAX_TURNS = 8` to limit the messages sent to the AI model.
6. **Error Handling:** Handles rate-limit errors, connection errors, and unexpected exceptions using `try-except`.
7. **Customer Support:** Responds in English or Telugu according to the customer's language.



## Sample Output

[log] get_price('cupcake', 6) -> 480
Total for 6 cupcakes: 480

Welcome to Sweet Crumbs Home Bakery!
Type 'bye' to exit.

You: My name is Sai.
Bot: Hello Sai! Welcome to Sweet Crumbs.

You: What is the price for two chocolate cakes?
Bot: Two chocolate cakes cost ₹1300.

You: What is my name?
Bot: Your name is Sai.

You: bye
Bot: Thank you for visiting Sweet Crumbs!

*Sample conversation for illustration; actual AI responses may vary.*

## Experiments

### 1. Prompt Rules
Removed the RULES section from the system prompt and tested delivery-related questions. Compared the responses with the rules restored.

### 2. Few-Shot Prompting
Created a simple business message classifier using three examples and tested it with five new messages.

### 3. JSON Output
Tested structured order information using JSON fields such as customer name, item, quantity, date, and eggless preference.

### 4. Conversation Memory
Changed `MAX_TURNS` to 2 and tested how trimming affects the chatbot's ability to remember earlier messages.

### 5. Custom Business
Rebuilt the system prompt and catalogue dictionary for a different business.

## Learning Outcomes

- Understanding system, user, and assistant message roles.
- Creating dynamic prompts using Python dictionaries and JSON.
- Writing reusable functions with type hints and docstrings.
- Understanding Python decorators.
- Implementing conversation history and memory trimming.
- Handling API errors using exception handling.
- Building a basic AI-powered business chatbot.

## Conclusion

Successfully developed a conversational AI chatbot for Sweet Crumbs Home Bakery using Python and the Groq API. The project demonstrates prompt engineering, price calculation, decorators, conversation memory, and error handling.