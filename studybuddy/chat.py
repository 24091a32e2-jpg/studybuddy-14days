
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# Initialize the LLM
llm = get_llm()

# StudyBuddy's personality and instructions
SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly and supportive study helper "
        "for beginners. Explain concepts in simple language. "
        "Encourage learners and help them prepare for exams. "
        "Remember the information shared earlier in this conversation "
        "by referring to the conversation history. "
        "Do not make up facts. At the end of every explanation, "
        "ask one check-your-understanding question."
    )
)


def chat(history, user_text):
    """
    Send a user message to the LLM and return the reply
    along with the updated conversation history.
    """

    # Initialize history with system message
    if not history:
        history = [SYSTEM_MESSAGE]

    # Add user's message
    updated_history = history + [
        HumanMessage(content=user_text)
    ]

    # Send complete conversation history to LLM
    reply = llm.invoke(updated_history)

    # Store AI response
    updated_history.append(reply)

    # Keep system message + last four messages
    updated_history = [updated_history[0]] + updated_history[-4:]

    return reply.content, updated_history


# Terminal chat loop
if __name__ == "__main__":

    history = [SYSTEM_MESSAGE]

    print("StudyBuddy: Hello! I'm your study assistant.")
    print("I can help you learn and prepare for exams.")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower().strip() in {"quit", "exit"}:
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        reply, history = chat(history, user_text)

        print("StudyBuddy:", reply)
