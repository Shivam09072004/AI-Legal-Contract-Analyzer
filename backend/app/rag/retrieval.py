import numpy as np
from sentence_transformers import SentenceTransformer
from app.rag.vector_store import get_index, get_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(query, k=3):
    query_embedding = model.encode([query])

    index = get_index()

    distances, indices = index.search(
        np.array(query_embedding),
        k
    )

    chunks = get_chunks()

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results