
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

llm = get_llm()

# Step 1: Explain the topic
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()

# Step 2: Convert explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
