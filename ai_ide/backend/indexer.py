import faiss
import numpy as np
from embeddings import embed

index = faiss.IndexFlatL2(384)
documents = []

def add_document(text):
    vec = embed(text)
    index.add(np.array([vec]).astype("float32"))
    documents.append(text)

def search(query, k=5):
    qvec = embed(query)
    D, I = index.search(np.array([qvec]).astype("float32"), k)
    return [documents[i] for i in I[0]]