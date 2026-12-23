Day 02 - Set Up and Make Your First LLM Call

What I Learned
- Virtual environment (.venv) is one clean box of packages per project.
- LangChain is one simple interface for many models and tools.
- API key is like a password, keep it in .env, never push to GitHub.
- System message = AI role, Human message = my question.
- Temperature 0 = steady, Temperature 1 = more creative.

Challenge
Question: What is BFSI? (5 to 7 lines)
- Exp 1 Patient teacher: explained slowly in simple words.
- Exp 2 Strict examiner: gave short, serious definition.
- Exp 3 Cricket friend: explained BFSI with cricket examples. Funniest.

Problem I Faced
Old model llama-3.3-70b-versatile was shut down by Groq, so I changed to openai/gpt-oss-120b and it worked.
