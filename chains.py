
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Get the LLM model from Day 3
llm = get_llm()

# Step 1: Explain the topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an AI study assistant.
        Explain Large Language Model (LLM) concepts
        to a {level} learner in under 120 words.
        Always explain topics in the context of
        Artificial Intelligence and Generative AI.
        Use simple and accurate language."""
    ),
    (
        "human",
        "Explain {topic} in the context of Large Language Models."
    ),
])

# Create explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    """You are an AI study assistant.

    Convert the following explanation into
    exactly 3 short and accurate revision points.

    Keep all points related to Large Language Models
    and Generative AI.

    Explanation:
    {text}

    Provide only 3 bullet points."""
)

# Create the two-step study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
