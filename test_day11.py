
from studybuddy.rag import ask_notes


print("\n===== STUDYBUDDY DAY 11 RAG TEST =====\n")


questions = [

    # Five answerable questions
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What is Generative AI?",
    "What are Large Language Models?",

    # Two questions not expected in the notes
    "What is the history of the Moon?",
    "Who invented teleportation?"

]


for index, question in enumerate(questions, 1):

    print("\n" + "=" * 60)

    print(f"QUESTION {index}: {question}")

    print("\nANSWER:")

    answer = ask_notes(question)

    print(answer)


print("\n===== DAY 11 TEST COMPLETED =====")
