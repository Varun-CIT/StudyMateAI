import faiss
import numpy as np


def build_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))

    return index
def search(query_embedding, index, chunks, k=3):

    D, I = index.search(
        np.array([query_embedding]),
        k
    )

    results = [chunks[i] for i in I[0]]

    return results