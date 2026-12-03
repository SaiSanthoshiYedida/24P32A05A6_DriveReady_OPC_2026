# Day 3 – Sweet Crumbs Assistant Using LangChain

## Project Overview

This project demonstrates how to build an AI-powered customer assistant for Sweet Crumbs Home Bakery using LangChain and the Groq Large Language Model (LLM).

The assistant answers customer questions about cake varieties, pricing, eggless options, and ordering requirements. It maintains conversation history and provides consistent responses based on predefined business information.

## Objectives

- Understand LangChain fundamentals.
- Create a prompt template using ChatPromptTemplate.
- Connect a Large Language Model using ChatGroq.
- Build an LLM chain using the LangChain Expression Language (LCEL).
- Maintain conversation history.
- Test AI responses using automated test cases.
- Create a basic AI agent using LangChain.

## Business Information

The assistant uses the following bakery information:

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 each |

Additional business rules:

- Cake orders require 24 hours' notice.
- All cakes have eggless versions.
- The assistant must not promise unconfirmed delivery locations or times.
- For unknown information, the assistant responds: "I'll check with the owner."

## Implementation

### 1. Groq LLM Integration

The ChatGroq model is initialized with a temperature setting of 0.3 to produce relatively consistent responses.

### 2. Prompt Template

ChatPromptTemplate defines the assistant's role, business facts, response rules, and output style.

### 3. LangChain Expression Language

The prompt, language model, and output parser are connected using LCEL:

chain = prompt | llm | StrOutputParser()

### 4. Conversation History

The assistant stores previous customer messages and responses to maintain context during the conversation.

### 5. Automated Testing

The program tests customer questions related to:

- Eggless cake availability
- Same-day order requirements
- Plum cake pricing
- Cupcake quantity pricing
- Delivery location enquiries

### 6. Agent Demonstration

A basic LangChain agent is created using the same model and system prompt.

At this stage, the agent has no external tools. Tool integration will be explored in the next task.

## Installation and Execution

Activate the existing Python virtual environment:

```powershell
.\Day-1\venv\Scripts\Activate.ps1
```

Install the required libraries if needed:

```powershell
python -m pip install langchain langchain-groq
```

Run the program from the repository root:

```powershell
python .\Day-3\task.py
```

The Groq API key must be configured in the project's root `.env` file.

## Test Results

**5 out of 5 test cases passed (100%).**

The tests verified the assistant's responses to common customer questions.

## Learning Outcomes

- Learned the fundamentals of LangChain.
- Created an LLM-powered chatbot using prompt templates.
- Connected a Groq model to a Python application.
- Implemented conversational memory.
- Built automated response tests.
- Explored the basic LangChain agent structure.

## Conclusion

The Sweet Crumbs Assistant demonstrates how LangChain can be used to create a business-oriented AI chatbot with structured prompts, conversation history, and automated testing.

This implementation forms the foundation for adding business tools and automation in future Agentic AI tasks.
