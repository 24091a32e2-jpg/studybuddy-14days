
from studybuddy.kb import build_index, get_retriever


store = build_index()

print("\nTotal stored chunks:", len(store.get()["ids"]))


# Five questions based on the available PDF documents
questions = [
    "What is artificial intelligence?",
    "How does generative AI create new content?",
    "How is machine learning related to artificial intelligence?",
    "What is the difference between a training set and a test set?",
    "What is test-set peeking and why should it be avoided?"
]

# =====================================
# FIVE SEMANTIC SEARCH QUESTIONS
# =====================================

print("\n========== FIVE SEARCH QUESTIONS ==========")

for question in questions:

    print("\nQuestion:", question)

    results = store.similarity_search(question, k=3)

    for i, doc in enumerate(results, start=1):

        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:600])


# =====================================
# K = 2 VS K = 6
# =====================================

question = "How does generative AI work?"

print("\n========== K = 2 ==========")

for doc in store.similarity_search(question, k=2):
    print(doc.metadata.get("source"), "page",
          doc.metadata.get("page"))


print("\n========== K = 6 ==========")

for doc in store.similarity_search(question, k=6):
    print(doc.metadata.get("source"), "page",
          doc.metadata.get("page"))


# =====================================
# MMR SEARCH
# =====================================

print("\n========== MMR SEARCH ==========")

retriever = get_retriever(k=4, search_type="mmr")

results = retriever.invoke(question)

for doc in results:

    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:250])


# =====================================
# NORMAL SEARCH VS MMR
# =====================================

print("\n========== NORMAL SEARCH VS MMR ==========")

normal = store.similarity_search(question, k=4)

mmr = store.max_marginal_relevance_search(
    question,
    k=4,
    fetch_k=20
)

print("\nNormal search results:", len(normal))
print("MMR search results:", len(mmr))
