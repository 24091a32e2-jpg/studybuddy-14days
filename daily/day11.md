
# Day 11 - Build a RAG Chatbot With Sources

## What I Learned

- Closed-book vs open-book LLMs.
- Retrieval-Augmented Generation (RAG).
- Retrieve, Augment and Generate.
- Grounding LLM answers using retrieved context.
- Displaying source filenames and page numbers.
- Handling questions not covered by the documents.

## Implementation

- Created studybuddy/rag.py.
- Connected ChromaDB retriever with the LLM.
- Implemented context formatting.
- Added source information to retrieved documents.
- Created the RAG chain using LangChain.

## Testing

Tested five questions related to the indexed documents and two questions outside the document context.

Checked answers and source references.

## Project Update

Added Ask My Notes mode to the Streamlit application.

## Outcome

Successfully implemented a RAG-based chatbot that retrieves relevant document chunks and generates context-grounded answers.

StudyBuddy v0.2
