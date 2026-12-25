
from studybuddy.chains import make_flashcards, make_quiz


topic = "Large Language Models"

# Generate flashcards
print("\n========== FLASHCARDS ==========\n")

flashcards = make_flashcards(topic)

for i, card in enumerate(flashcards.cards, start=1):
    print(f"Card {i}")
    print("Q:", card.question)
    print("A:", card.answer)
    print()


# Generate quiz
print("\n========== STUDYBUDDY QUIZ ==========\n")

quiz = make_quiz(topic)

score = 0

for i, question in enumerate(quiz.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    answer = input("Enter your answer (1-4): ")

    if not answer.isdigit() or not 1 <= int(answer) <= 4:
        print("Invalid input! No point awarded.")
        continue

    selected_index = int(answer) - 1

    if selected_index == question.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print(
            "Correct answer:",
            question.options[question.correct_index]
        )

print("\n========== QUIZ RESULT ==========")
print(f"Your score: {score}/{len(quiz.questions)}")
print("Keep learning with StudyBuddy!")
