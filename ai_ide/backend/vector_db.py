import faiss
import numpy as np

index = faiss.IndexFlatL2(384)

def add_vector(vec):
    index.add(np.array([vec]).astype("float32"))

def search(vec):
    return index.search(np.array([vec]).astype("float32"), 5)