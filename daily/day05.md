
# Day 05 - Structured Output: Flashcards and Quizzes

## Topics Learned

1. Free text vs Structured Output
2. Pydantic Models
3. Field Descriptions and Validation
4. LangChain with_structured_output()
5. Flashcard Generation
6. Quiz Generation
7. Validating Model Responses

## Tasks Completed

- Created Flashcard and FlashcardSet Pydantic models.
- Created QuizQuestion and QuizSet models.
- Generated five flashcards using structured output.
- Generated three multiple-choice quiz questions.
- Validated correct answer indexes between 0 and 3.
- Built an interactive terminal quiz.
- Implemented score calculation.

## Project Files Updated

- studybuddy/schemas.py
- studybuddy/chains.py
- test_day05.py

## Key Learning

Structured output allows LLM responses to be returned
in a predefined format instead of unstructured text.

Pydantic validates the structure and helps ensure
the generated data follows the expected schema.
