from sentence_transformers import SentenceTransformer
import numpy as np

print("===== NEW EMBEDDINGS FILE LOADED =====")

model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embeddings(chunks):

    print("generate_embeddings() called")

    texts = []

    for chunk in chunks:
        texts.append(chunk["text"])

    print("Number of texts:", len(texts))
    print("First text type:", type(texts[0]))

    embeddings = []

    for text in texts:
        embeddings.append(
            model.encode(str(text))
        )

    return np.array(embeddings)