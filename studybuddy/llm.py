
from dotenv import load_dotenv
from langchain_groq import ChatGroq


def get_llm():
    # Load API key from .env
    load_dotenv()

    # Create the chat model
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3,
        max_tokens=512
    )

    # Return the model
    return llm
