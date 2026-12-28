# Day 08 - Document Loaders and Summarisation

## Topics Learned

1. LangChain Documents
2. Document Loaders
3. PDF, TXT and Web Page Loading
4. Document Metadata
5. Stuff Summarisation
6. Map-Reduce Summarisation
7. Context Windows and Token Limits

## Challenge

Loaded one PDF, one web page and one text file using LangChain document loaders.

Printed document counts and metadata.

Generated:
- Web page summary using Stuff summarisation.
- PDF summary using Map-Reduce summarisation.

## Stuff vs Map-Reduce

**Stuff Summarisation:** Combines all document text into one prompt and generates a summary. It is suitable for smaller documents.

**Map-Reduce Summarisation:** Summarises individual document pages first and combines their summaries into one final summary. It is suitable for larger documents.

## Comparison

- Stuff summarisation was faster for the short web page.
- Map-Reduce handled the PDF page by page.
- Both methods generated useful summaries.
- The better summary depends on the document and the amount of detail required.

## Project Task

Created `studybuddy/loaders.py` to load PDF and TXT files from the data folder.

Added summarisation functions to `studybuddy/chains.py`.

Integrated a **Summarise my notes** feature into the Streamlit application.

## Outcome

StudyBuddy can now read my own study materials and generate beginner-friendly summaries using LangChain.

It is moving towards becoming a personalised AI study assistant.
