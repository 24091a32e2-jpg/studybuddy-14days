
# Day 04 - Prompt Templates and First Chain

## Topics Learned

1. Prompt Templates
2. LangChain Expression Language (LCEL)
3. Output Parsers
4. Workflows vs AI Agents
5. Batch Processing

## Project Task

Created `studybuddy/chains.py` with two chains:

- explain_chain: Explains a given topic according to the learner's level.
- study_chain: Converts the explanation into three short revision points.

Used ChatPromptTemplate, StrOutputParser and LCEL pipe syntax.

Tested the workflow using three topics:
- Tokens
- Temperature
- Context Window

Used `.batch()` to process multiple topics.

## Workflow vs Agent

A workflow follows predefined steps designed by the developer, whereas an AI agent decides its actions dynamically based on the task.

## Outcome

Successfully built my first two-step AI workflow using LangChain.

- Created `explain_chain` to explain topics based on the learner's level.
- Created `study_chain` to convert explanations into three revision points.
- Used LCEL pipe syntax (`|`) to connect different components.
- Used `StrOutputParser` to convert AI responses into plain text.
- Used `.batch()` to process multiple topics at once.

Tested the workflow with Tokens, Temperature, and Context Window.
