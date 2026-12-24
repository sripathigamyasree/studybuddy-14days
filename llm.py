import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm():
    provider = os.getenv("LLM_PROVIDER", "groq_large")

    if provider == "groq_small":
        return ChatGroq(model="openai/gpt-oss-20b", temperature=0.7)
    elif provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model="llama3.2")
    else:
        return ChatGroq(model="openai/gpt-oss-120b", temperature=0.7)