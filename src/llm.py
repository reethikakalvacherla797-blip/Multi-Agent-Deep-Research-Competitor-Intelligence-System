import os
from langchain_groq import ChatGroq

def ask_llm(prompt: str):
    key = os.getenv("GROQ_API_KEY", "").strip()
    if not key:
        return None
    model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    return str(ChatGroq(model=model, temperature=0.1, api_key=key).invoke(prompt).content)
