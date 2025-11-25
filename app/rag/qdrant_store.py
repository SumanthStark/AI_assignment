# app/rag/qdrant_store.py

from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from sentence_transformers import SentenceTransformer

COLLECTION_NAME = "documents"

# Qdrant local file DB
qdrant = QdrantClient(path="qdrant_db")

embed_model = SentenceTransformer("all-MiniLM-L6-v2")

# Ensure collection exists
if COLLECTION_NAME not in [c.name for c in qdrant.get_collections().collections]:
    qdrant.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )

def embed_text(text: str):
    return embed_model.encode(text).tolist()

def add_docs(docs):
    points = []
    for i, doc in enumerate(docs):
        vector = embed_text(doc.page_content)
        points.append(
            PointStruct(
                id=i,
                vector=vector,
                payload={"text": doc.page_content}
            )
        )
    qdrant.upsert(collection_name=COLLECTION_NAME, points=points)
    print("PDF added to Qdrant successfully!")

def query_top_k(query: str, k=5):
    qvec = embed_text(query)

    res = qdrant.search(
        collection_name=COLLECTION_NAME,
        query_vector=qvec,
        limit=k,
    )

    class SimpleDoc:
        def __init__(self, text):
            self.page_content = text

    return [SimpleDoc(r.payload["text"]) for r in res]
