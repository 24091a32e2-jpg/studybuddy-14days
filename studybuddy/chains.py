
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Initialize LLM
llm = get_llm()


# =====================================
# DAY 4 - TWO-STEP STUDY WORKFLOW
# =====================================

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


# =====================================
# DAY 8 - DOCUMENT SUMMARISATION
# =====================================

summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, a helpful study assistant.

    Summarise the following study material for a beginner.

    Give:
    1. A simple introduction.
    2. Important concepts.
    3. Key points in bullet form.
    4. A short conclusion.

    Study material:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | StrOutputParser()
)


# Stuff summarisation
def summarise_documents(documents):

    text = "\n\n".join(
        doc.page_content for doc in documents
    )

    if not text.strip():
        return "No readable text found."

    return summarise_chain.invoke({
        "text": text
    })


# Map-Reduce summarisation
def summarise_map_reduce(documents):

    if not documents:
        return "No documents found."

    page_summaries = []

    # MAP STEP: Summarise each page sequentially
    for index, doc in enumerate(documents, start=1):

        print(
            f"Summarising PDF page {index}/{len(documents)}...",
            flush=True
        )

        summary = summarise_chain.invoke({
            "text": doc.page_content
        })

        page_summaries.append(summary)

    # REDUCE STEP: Combine individual summaries
    print("Combining page summaries...", flush=True)

    combined_text = "\n\n".join(page_summaries)

    final_summary = summarise_chain.invoke({
        "text": combined_text
    })

    return final_summary
