from app.rag.qdrant_store import add_docs, query_top_k
from langchain_core.documents import Document

def test_rag_retrieval():
    add_docs([Document(page_content="Birds can fly and migrate.")])

    results = query_top_k("fly")

    assert len(results) > 0
    assert "fly" in results[0].page_content.lower()
