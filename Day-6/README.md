
# Day 6 - Sweet Crumbs LangGraph Router

## Objective

Build an AI bakery assistant using LangGraph that classifies customer messages and routes them to the correct agent.

## Technologies

- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic
- CSV

## Files

- task.py - Main AI router, agents, tools and workflow
- README.md - Project documentation

## Features

1. Structured intent classification
2. FAQ agent
3. Order agent
4. Bakery price tool
5. Bakery opening hours tool
6. FAQ search tool
7. Order logging tool
8. StateGraph workflow
9. Conditional routing
10. Graph streaming
11. Automated testing
12. Interactive chatbot

## Workflow

START
  |
  v
CLASSIFY CUSTOMER MESSAGE
  |
  |--- order ---> ORDER AGENT ---> END
  |
  |--- faq ----> FAQ AGENT ----> END
  |
  |--- other --> OTHER NODE ---> END

## Setup

Install dependencies:

    pip install langchain langchain-groq langgraph pydantic typing-extensions python-dotenv

Create a .env file in the repository root:

    GROQ_API_KEY=your_groq_api_key

Keep your API key private.

## Run

From the repository root:

    python .\Day-6\task.py

## Test

Choose option 1 to run automated tests.

Choose option 2 to start the chatbot.

Choose option 3 to exit.

## Concepts Learned

- Workflow vs Agent
- Intent Classification
- Structured Output
- StateGraph
- State and Nodes
- START and END
- Conditional Edges
- Agent Routing
- Graph Streaming
- Tool Calling
