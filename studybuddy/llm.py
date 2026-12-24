
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm():
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.3,
            max_tokens=512
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=0.3
        )

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")
