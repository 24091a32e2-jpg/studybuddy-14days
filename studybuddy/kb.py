from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


# =====================================
# DAY 9 - DOCUMENT CHUNKING
# =====================================

def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    """
    Split documents into smaller chunks for efficient retrieval.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = splitter.split_documents(docs)

    return chunks


# =====================================
# DAY 9 - TEXT EMBEDDINGS
# =====================================

def get_embeddings():
    """
    Load a free local Hugging Face embedding model.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings