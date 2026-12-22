
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain what an AI agent is."

system_messages = [
    "You are a patient teacher. Explain everything for beginners.",
    "You are a strict examiner. Give a precise and technical answer.",
    "You are a friendly person. Explain everything using cricket examples."
]

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    max_tokens=256
)

for i, system_message in enumerate(system_messages, start=1):

    print(f"\n===== EXPERIMENT {i} =====")
    print("System:", system_message)

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print("\nAI Response:")
    print(response.content)

print("\n===== TEMPERATURE COMPARISON =====")

for temp in [0, 1]:

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temp,
        max_tokens=256
    )

    response = llm.invoke([
        ("system", "You are a creative teacher."),
        ("human", "Explain AI agents using a simple example.")
    ])

    print(f"\nTemperature: {temp}")
    print(response.content)

