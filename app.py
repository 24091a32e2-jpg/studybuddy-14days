
import streamlit as st

from studybuddy.chat import chat

from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_documents,
)

from studybuddy.loaders import load_all

# DAY 11 - RAG
from studybuddy.rag import ask_notes


# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudyBuddy")
st.caption("Your friendly AI study assistant")


# ---------------------------------
# SESSION STATE
# ---------------------------------

if "history" not in st.session_state:
    st.session_state.history = []


# ---------------------------------
# SIDEBAR
# ---------------------------------

st.sidebar.title("StudyBuddy Menu")

mode = st.sidebar.radio(
    "Choose a mode",
    [
        "Chat",
        "Explain",
        "Flashcards",
        "Summarise my notes",
        "Ask my notes"
    ]
)


# ---------------------------------
# CHAT MODE
# ---------------------------------

if mode == "Chat":

    st.header("💬 Chat with StudyBuddy")

    for message in st.session_state.history:

        if message.type == "human":
            with st.chat_message("user"):
                st.write(message.content)

        elif message.type == "ai":
            with st.chat_message("assistant"):
                st.write(message.content)

    user_text = st.chat_input(
        "Ask me anything you are studying..."
    )

    if user_text:

        with st.chat_message("user"):
            st.write(user_text)

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:

                    reply, updated_history = chat(
                        st.session_state.history,
                        user_text
                    )

                    st.session_state.history = updated_history

                    st.write(reply)

                except Exception as e:
                    st.error(f"Something went wrong: {e}")


# ---------------------------------
# EXPLAIN MODE
# ---------------------------------

elif mode == "Explain":

    st.header("📖 Explain a Topic")

    topic = st.sidebar.text_input(
        "Enter a topic to explain",
        placeholder="Example: Generative AI"
    )

    if st.sidebar.button("Explain"):

        if topic.strip():

            with st.spinner("Preparing your explanation..."):

                try:

                    result = study_chain.invoke({
                        "topic": topic,
                        "level": "beginner"
                    })

                    st.subheader(f"Explanation: {topic}")
                    st.write(result)

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter a topic first.")


# ---------------------------------
# FLASHCARDS MODE
# ---------------------------------

elif mode == "Flashcards":

    st.header("🗂️ Generate Flashcards")

    topic = st.sidebar.text_input(
        "Enter a topic for flashcards",
        placeholder="Example: Machine Learning"
    )

    if st.sidebar.button("Flashcards"):

        if topic.strip():

            with st.spinner("Generating your flashcards..."):

                try:

                    result = make_flashcards(topic)

                    data = (
                        result.model_dump()
                        if hasattr(result, "model_dump")
                        else result
                    )

                    cards = next(
                        (
                            value for value in data.values()
                            if isinstance(value, list)
                        ),
                        []
                    )

                    if not cards:
                        st.warning(
                            "No flashcards were returned. "
                            "Please check your FlashcardSet schema."
                        )

                    for index, card in enumerate(cards, start=1):

                        if hasattr(card, "model_dump"):
                            card = card.model_dump()

                        question = (
                            card.get("question")
                            or card.get("front")
                            or card.get("term")
                            or "Question"
                        )

                        answer = (
                            card.get("answer")
                            or card.get("back")
                            or card.get("definition")
                            or "Answer"
                        )

                        with st.expander(
                            f"Flashcard {index}: {question}"
                        ):
                            st.write(f"**Answer:** {answer}")

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter a topic first.")


# ---------------------------------
# DAY 8 - SUMMARISE MY NOTES
# ---------------------------------

elif mode == "Summarise my notes":

    st.header("📚 Summarise my notes")

    st.write(
        "StudyBuddy reads your PDF and TXT files "
        "and generates beginner-friendly summaries."
    )

    if st.button("Summarise my notes"):

        with st.spinner("Reading your study materials..."):

            try:

                documents = load_all("data")

                if documents:

                    st.success(
                        f"Successfully loaded {len(documents)} documents."
                    )

                    summary = summarise_documents(documents)

                    st.subheader("Your Summary")
                    st.write(summary)

                else:

                    st.warning(
                        "No PDF or TXT documents found in data folder."
                    )

            except Exception as e:
                st.error(f"Summarisation failed: {e}")


# ---------------------------------
# DAY 11 - ASK MY NOTES (RAG)
# ---------------------------------

elif mode == "Ask my notes":

    st.header("📖 Ask My Notes")

    st.write(
        "Ask questions about your uploaded study materials. "
        "StudyBuddy will retrieve relevant information "
        "and show the sources."
    )

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What is Artificial Intelligence?"
    )

    if st.button("Ask StudyBuddy"):

        if question.strip():

            with st.spinner("Searching your notes..."):

                try:

                    answer = ask_notes(question)

                    st.subheader("Answer")

                    st.write(answer)

                    st.info(
                        "StudyBuddy generates answers using "
                        "your indexed study materials."
                    )

                    with st.expander("📚 View Sources and References"):

                        st.write(
                            "Source references are included "
                            "in the answer above."
                        )

                except Exception as e:

                    st.error(
                        f"Unable to answer your question: {e}"
                    )

        else:

            st.warning("Please enter a question first.")


# ---------------------------------
# FOOTER
# ---------------------------------

st.sidebar.divider()

st.sidebar.caption("Made with ❤️ using Python and Streamlit")

st.sidebar.caption("StudyBuddy v0.2")
