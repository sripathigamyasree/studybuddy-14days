# Day 13 - AI Agent in n8n

## What I built
Chat Trigger -> AI Agent
- Chat Model: Groq (openai/gpt-oss-120b)
- Memory: Simple Memory
- Tools: Wikipedia, Calculator

## Tests
1. "I am studying Photosynthesis today."
   Agent replied normally, no tool used.
2. "What is chlorophyll and why is it green?"
   Agent used the Wikipedia tool.
3. "12 topics, 35 minutes each. Total minutes?"
   Agent used Calculator: 12*35 = 420.
4. "What topic am I studying today?"
   Agent remembered: Photosynthesis.

## Learning
Day 12 workflow was fixed. The same steps ran every time.
An AI Agent decides by itself which tool to use,
based on the question.
