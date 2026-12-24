
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3
    ),

    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    ),

    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

prompts = [
    "What is generative AI? Answer in two lines.",
    "Explain the difference between AI and machine learning.",
    "What is an AI agent? Give one practical example."
]

for name, model in models.items():

    print("\n==========", name, "==========")

    for prompt in prompts:
        try:
            start = time.time()
            response = model.invoke(prompt)
            elapsed = time.time() - start

            print("\nPrompt:", prompt)
            print("Time:", round(elapsed, 2), "seconds")
            print("Answer:", response.content)

        except Exception as e:
            print(f"\n{name} failed: {e}")
