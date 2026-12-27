# Day 7 – Mini Project: StudyBuddy Web App with Streamlit

**Date:** 27/12/2026

## Learning Objectives
- Learned the basics of Streamlit and how to create web applications using Python.
- Understood Streamlit chat elements such as `st.chat_input()` and `st.chat_message()`.
- Learned how `st.session_state` maintains chat history between interactions.
- Understood how to create a sidebar with different study modes.
- Learned how to keep API keys secure using environment variables or Streamlit secrets.

## Tasks Completed
- Created a Streamlit application for the StudyBuddy project.
- Integrated the language model using the existing `get_llm()` function.
- Implemented a chat interface to ask study-related questions.
- Used session state to maintain conversation history.
- Added study modes for Chat, Explain, and Flashcards.
- Integrated the existing `study_chain` for topic explanations.
- Integrated `make_flashcards()` to generate flashcards.
- Displayed generated flashcards using Streamlit expanders.
- Tested the application locally using `streamlit run app.py`.

## Key Learnings
- Streamlit makes it easier to build interactive web applications using Python.
- Session state helps preserve information between app interactions.
- LangChain chains can be integrated into a Streamlit application.
- Structured outputs can be displayed in a user-friendly format.
- API keys should never be hardcoded or uploaded to GitHub.

## Challenges Faced
Built a Streamlit-based StudyBuddy web application by integrating the existing LangChain workflows. Implemented an interactive chat interface,
maintained conversation history using session state, and added Explain and Flashcards features to make learning easier. 
Tested the application locally -and explored how to convert an AI project into a user-friendly web app.

## Project Output
**Project Name:** StudyBuddy v0.1

**Technology Used:** Python, Streamlit, LangChain, Pydantic and LLM.

## Conclusion
Successfully worked on converting the StudyBuddy project into an interactive web application using Streamlit. This helped connect the concepts learned in the previous days and provided practical experience in building an AI-powered study assistant.
