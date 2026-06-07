import faiss
import pickle

from src.embeddings import model
from src.retriever import search
from src.rag import generate_answer


# Load FAISS index
index = faiss.read_index("storage/faiss.index")

# Load chunks
with open("storage/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print("StudyMate AI is ready!")

while True:

    question = input("\nAsk a question (or type 'exit'): ")

    if question.lower() == "exit":
        break

    # Convert question to embedding
    query_embedding = model.encode(question)

    # Retrieve more chunks (IMPORTANT FIX)
    results = search(query_embedding, index, chunks, k=8)

    # Build context
    context = "\n\n".join(results)

    # Generate answer
    answer = generate_answer(context, question)

    print("\nAnswer:\n")
    print(answer)

    print("\nSources:")
    for i in range(len(results)):
        print(f"- Chunk {i+1}")