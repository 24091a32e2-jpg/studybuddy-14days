import numpy as np
from itertools import combinations

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings


# =====================================
# TASK 1 - TEST DIFFERENT CHUNK SIZES
# =====================================

docs = load_all("data")

print("\nDOCUMENT CHUNKING EXPERIMENT")

for size in [300, 1000, 2000]:

    chunks = split_docs(
        docs,
        chunk_size=size,
        chunk_overlap=200
    )

    print(f"\nChunk Size: {size}")
    print("Total Chunks:", len(chunks))

    for i, chunk in enumerate(chunks[:2]):
        print(f"\nChunk {i + 1}:")
        print(chunk.page_content[:200])


# =====================================
# TASK 2 - GENERATE EMBEDDINGS
# =====================================

embeddings = get_embeddings()

sentences = [
    "Generative AI creates new content using machine learning.",
    "Large language models generate human-like text.",
    "AI models can generate images and answer questions.",
    "Tax filing requires submitting financial information.",
    "Plants need sunlight and water to grow.",
    "Cooking pasta requires boiling water."
]

vectors = embeddings.embed_documents(sentences)


# =====================================
# TASK 3 - COSINE SIMILARITY
# =====================================

def cosine(x, y):

    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


print("\nCOSINE SIMILARITY SCORES")

for i, j in combinations(range(len(sentences)), 2):

    score = cosine(vectors[i], vectors[j])

    print(f"\nSentence {i + 1}: {sentences[i]}")
    print(f"Sentence {j + 1}: {sentences[j]}")
    print(f"Similarity Score: {score:.4f}")