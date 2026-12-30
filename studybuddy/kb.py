
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


# =====================================
# DAY 9 - DOCUMENT CHUNKING
# =====================================

def split_docs(docs, chunk_size=500, chunk_overlap=100):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    return splitter.split_documents(docs)


# =====================================
# DAY 9 - EMBEDDINGS
# =====================================

def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


# =====================================
# DAY 10 - VECTOR STORE
# =====================================

COLLECTION_NAME = "studybuddy_day10_v2"
PERSIST_DIRECTORY = "./chroma_db"


def build_index(data_dir="data"):

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    existing_ids = store.get(limit=1)["ids"]

    if not existing_ids:

        print("Building improved StudyBuddy knowledge base...")

        documents = load_all(data_dir)
        chunks = split_docs(documents)

        if chunks:
            store.add_documents(chunks)
            print(f"Successfully indexed {len(chunks)} chunks!")

        else:
            print("No document chunks found.")

    else:

        print("Existing improved vector database found.")
        print("Skipping indexing to avoid duplicates.")

    return store


# =====================================
# DAY 10 - RETRIEVER
# =====================================

def get_retriever(k=4, search_type="similarity"):

    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k": k,
            **({"fetch_k": 20} if search_type == "mmr" else {})
        }
    )
