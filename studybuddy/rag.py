
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# =====================================
# DAY 11 - RAG CHATBOT
# =====================================

# Get the document retriever
retriever = get_retriever(k=4)


# Format retrieved documents with source information
def format_docs(docs):

    formatted_docs = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page", "-")

        # Convert zero-based PDF page to human-readable page
        if isinstance(page, int):
            page = page + 1

        formatted_docs.append(
            f"Source: {source} | Page: {page}\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([

    (
        "system",

        """You are StudyBuddy, a friendly study assistant.

        Answer the user's question ONLY using the provided context.

        Follow these rules:

        1. Use only information from the context.
        2. Do not use outside knowledge.
        3. If the context does not contain the answer,
           respond exactly:
           I don't know from these notes.
        4. Give simple and beginner-friendly explanations.
        5. Mention the actual source filename and page number.
        6. Never invent sources or page numbers.

        Context:
        {context}
        """
    ),

    ("human", "{question}")

])


# Build RAG chain
rag_chain = (

    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }

    | rag_prompt
    | get_llm()
    | StrOutputParser()

)


# Function to ask questions
def ask_notes(question):

    return rag_chain.invoke(question)
