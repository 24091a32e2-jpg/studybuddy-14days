
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Get the LLM
llm = get_llm()


# =====================================
# DAY 4 - TWO-STEP STUDY WORKFLOW
# =====================================
1

# Step 1: Explain the topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain topics to a {level} learner in under 120 words."
    ),
    (
        "human",
        "Explain {topic} in the context of Generative AI."
    ),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    """Turn this explanation into exactly 3 short,
    accurate revision bullet points:

    {text}"""
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# =====================================
# DAY 5 - STRUCTURED OUTPUT
# =====================================

# Generate 5 flashcards
def make_flashcards(topic):

    card_maker = get_llm().with_structured_output(FlashcardSet)

    prompt = f"""
    Generate exactly 5 beginner-friendly flashcards
    about {topic}.

    Each flashcard must have:
    - A short question
    - A clear one-line answer

    Keep the information accurate and simple.
    """

    result = card_maker.invoke(prompt)

    return result


# Generate 3 multiple-choice quiz questions
def make_quiz(topic):

    quiz_maker = get_llm().with_structured_output(QuizSet)

    prompt = f"""
    Generate exactly 3 beginner-friendly multiple-choice
    questions about {topic}.

    Each question must have exactly 4 options.

    correct_index must be:
    0 = first option
    1 = second option
    2 = third option
    3 = fourth option

    Ensure the correct answer is accurate.
    """

    result = quiz_maker.invoke(prompt)

    # Validate correct answer indexes
    for question in result.questions:
        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index")

    return result
