# Day 6 - A Chatbot That Remembers

## What I learned
- LLM has no memory, we must send full history every time
- SystemMessage for persona, HumanMessage and AIMessage for chat
- Trimming: keep system message + last 4 messages

## What I built
- chat.py: PERSONA, new_history(), chat(history, user_text)
- run_day6.py: terminal chat loop, type quit to stop
- Option 1: full memory, Option 2: trimmed to last 4

## Test Result
Test 1 Full Memory:
- Told name Gamya and exam Jan 10
- Asked after 2 other questions
- Result: It remembered correctly. History = 9 messages

Test 2 Trimmed Memory:
- Same chat with last 4 messages only
- Result: It forgot name and exam date

## Key Takeaway
Memory is not magic. It is just resending history. Trimming controls cost, but we can lose important context.

## Run
python run_day6.py
