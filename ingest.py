from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from src.embeddings import generate_embeddings
from src.retriever import build_index

import faiss
import pickle

print("Loading PDF...")

text = load_pdf("data/12th_Chemistry_Vol-1_EM_Text.pdf")

print("Creating chunks...")

chunks = create_chunks(text)

print(f"Chunks created: {len(chunks)}")

print("Generating embeddings...")

embeddings = generate_embeddings(chunks)

print("Building FAISS index...")

index = build_index(embeddings)

print("Saving FAISS index...")

faiss.write_index(
    index,
    "storage/faiss.index"
)

print("Saving chunks...")

with open(
    "storage/chunks.pkl",
    "wb"
) as f:
    pickle.dump(
        chunks,
        f
    )

print("Done!")