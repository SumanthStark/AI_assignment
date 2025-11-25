# app/rag/chroma_store.py

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

CHROMA_PATH = "chroma_db"

# Updated embeddings (no warnings)
EMBED_MODEL = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Updated Chroma (no warnings)
vectordb = Chroma(
    collection_name="pdf_chunks",
    embedding_function=EMBED_MODEL,
    persist_directory=CHROMA_PATH
)

def add_docs(docs: list[Document]):
    vectordb.add_documents(docs)

def query_top_k(query: str, k: int = 5):
    return vectordb.similarity_search(query, k=k)
