
# Day 9 - Split Text and Turn It Into Embeddings

## What I Learned

- Learned why documents are divided into smaller chunks.
- Understood RecursiveCharacterTextSplitter.
- Learned the importance of chunk size and overlap.
- Understood how embeddings represent the meaning of text.
- Learned cosine similarity to compare text embeddings.
- Explored Hugging Face's local embedding model.

## Chunking Experiment

Tested three different chunk sizes:

| Chunk Size | Number of Chunks |
|---|---|
| 300 | 12,727 |
| 1000 | 1,898 |
| 2000 | 1,056 |

## Selected Chunk Size

1000 characters with 200 overlap.

Reason: It provides a good balance between preserving context and creating manageable chunks for efficient retrieval.

## Embedding Experiment

Model: sentence-transformers/all-MiniLM-L6-v2

Generated embeddings for six sentences:
- Three sentences related to Generative AI.
- Three sentences about unrelated topics.

Calculated cosine similarity for all sentence pairs.

Observation: Related sentences generally showed higher similarity scores than unrelated sentences.

## Project Task

Created `studybuddy/kb.py` with:

- split_docs(docs)
- get_embeddings()

These functions will help StudyBuddy split documents and convert text into embeddings for future semantic search.

## Outcome

Successfully explored document chunking, embeddings, and cosine similarity as the foundation for building a knowledge retrieval system in StudyBuddy.
