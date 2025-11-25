# app/rag/ingest_pdf.py

from app.rag.pdf_loader import load_pdf
from app.rag.qdrant_store import add_docs

def ingest_pdf(path: str):
    print("Loading PDF:", path)
    docs = load_pdf(path)
    print("Pages loaded:", len(docs))
    add_docs(docs)
