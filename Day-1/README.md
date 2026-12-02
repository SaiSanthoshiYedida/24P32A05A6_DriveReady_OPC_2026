# Day 1 - AI Chatbot

## Project Introduction

In this project, I created an AI chatbot for a home bakery called **Sweet Crumbs** using Python and the Groq API.

The chatbot helps customers get information about cakes, prices, eggless options, and order requirements.

## Technologies Used

- Python
- Groq API
- GPT-OSS-20B
- python-dotenv

## Business Details
    
| Cake | Price |
|---|---:|
| Plum Cake | Rs. 500 |
| Chocolate Cake | Rs. 650 |
| Cupcake | Rs. 80 |

- All cakes are available in eggless versions.
- Orders must be placed at least 24 hours in advance.

## Experiments

### 1. Temperature Comparison

I tested the chatbot using two temperature values: 0.2 and 1.2.

- At 0.2, the chatbot gave almost the same answer every time.
- At 1.2, it generated different and creative answers.

**Learning:** Low temperature gives consistent answers, while high temperature gives more variety.

### 2. Hallucination Test

I asked the chatbot: "Do you deliver to Kakinada?"

The chatbot said that delivery was available, even though this information was not provided.

**Learning:** AI sometimes gives incorrect information confidently. This is called hallucination.

### 3. Memory Test

I told the chatbot, "My name is Ravi."

- In a separate API call, it could not remember my name.
- When I included the previous conversation, it correctly remembered my name.

**Learning:** Conversation history helps AI remember previous messages.

### 4. Token Comparison

I asked the same question in English and Telugu.

| Language | Prompt Tokens | Completion Tokens | Total Tokens |
|---|---:|---:|---:|
| English | 194 | 80 | 274 |
| Telugu | 195 | 81 | 276 |

**Learning:** Different languages can use different numbers of tokens.

### 5. Business AI Assistant

I asked three customer questions:

1. What cakes do you sell?
2. What is the price of a chocolate cake?
3. Can I get an eggless cake today evening?

The chatbot correctly provided cake prices, explained eggless availability, and followed the 24-hour advance-order rule.

**Learning:** An AI chatbot can help businesses answer common customer questions.

## How to Run

1. Install the required packages:

```bash
pip install groq python-dotenv
```

2. Add your Groq API key to the `.env` file:

```env
GROQ_API_KEY=your_api_key
```

3. Run the program:

```bash
python Day-1/task.py
```

4. Select an experiment from the menu.

## Conclusion

I learned how to create an AI chatbot and understood temperature, hallucination, memory, token usage, and how AI can help a real business.

