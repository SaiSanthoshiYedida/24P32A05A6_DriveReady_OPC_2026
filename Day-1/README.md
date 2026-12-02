# \# Day 1 - AI Chatbot Experiments

# 

# \## Project: Sweet Crumbs Home Bakery AI Assistant

# 

# \### Objective

# To build a simple AI chatbot using Python and Groq API.

# 

# \### Technologies Used

# \- Python

# \- Groq API

# \- GPT-OSS-20B Model

# \- VS Code

# 

# \## Experiment 1: Temperature Comparison

# 

# \*\*Temperature 0.2:\*\*

# \- Generated the same tagline in all three attempts.

# \- Responses were consistent.

# 

# \*\*Temperature 1.2:\*\*

# \- Generated different taglines.

# \- Responses were more creative.

# 

# \*\*Conclusion:\*\* Low temperature gives consistent responses, while high temperature gives creative responses.

# 

# \## Experiment 2: Hallucination Test

# 

# \*\*Question:\*\* Do you deliver to Kakinada?

# 

# \*\*Observation:\*\*

# \- AI replied that Sweet Crumbs delivers to Kakinada.

# \- But delivery information was not provided in the business facts.

# \- AI invented information.

# 

# \*\*Conclusion:\*\* This is called AI hallucination.

# 

# \## Experiment 3: Memory Test

# 

# \*\*Part A: Separate API Calls\*\*

# \- First, AI was told: My name is Ravi.

# \- In the second API call, AI could not remember the name.

# 

# \*\*Part B: Conversation History Included\*\*

# \- Both messages were included in the conversation history.

# \- AI correctly answered: Your name is Ravi.

# 

# \*\*Conclusion:\*\* AI needs conversation history to remember previous messages.

# 

# \## Experiment 4: Token Comparison

# 

# \*\*English Question:\*\* What is the price of a chocolate cake?

# \- Prompt tokens: 194

# \- Completion tokens: 80

# \- Total tokens: 274

# 

# \*\*Telugu Question:\*\* What is the price of a chocolate cake? (చాక్లెట్ కేక్ ధర ఎంత?)

# \- Prompt tokens: 195

# \- Completion tokens: 81

# \- Total tokens: 276

# 

# \*\*Conclusion:\*\* Telugu used one more prompt token than English in this experiment.

# 

# \## Experiment 5: Business AI Assistant

# 

# \*\*Question 1:\*\* What cakes do you sell?

# \- Plum Cake: Rs. 500

# \- Chocolate Cake: Rs. 650

# \- Both have eggless versions.

# 

# \*\*Question 2:\*\* What is the price of a chocolate cake?

# \- AI correctly answered Rs. 650.

# 

# \*\*Question 3:\*\* Can I get an eggless cake today evening?

# \- AI explained that 24 hours' advance notice is required.

# \- It did not promise an order for the same evening.

# 

# \*\*Conclusion:\*\* The chatbot successfully answered customer questions using business facts.

# 

# \## Overall Conclusion

# 

# I learned about temperature, hallucination, conversation memory, token usage and business AI assistants through these five experiments.


