
# Day 10 - Vector Stores and Retrievers

## Learning
- Vector stores and vector databases.
- ChromaDB.
- Semantic search.
- Persistent vector storage.
- Retrievers and top-k search.
- Maximum Marginal Relevance (MMR).

## Project Implementation

Created a persistent ChromaDB vector store for StudyBuddy.

Implemented:
- build_index()
- get_retriever()
- Similarity search
- MMR search
- Duplicate indexing prevention

Chunk size: 500
Chunk overlap: 100
Total stored chunks: 3600

## Search Experiments

Tested five questions about Artificial Intelligence,
Generative AI and Machine Learning.

Compared:
- Normal similarity search
- k=2
- k=6
- MMR retrieval

## Observations

- Similarity search retrieves passages based on meaning.
- Increasing k returns more passages.
- MMR provides more diverse results.
- Persistent storage avoids indexing documents again.

## Outcome

Successfully implemented a persistent ChromaDB
knowledge base and semantic retrieval system
for the StudyBuddy project.
