from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from src.embeddings import (
    generate_embeddings,
    model
)
from src.retriever import (
    build_index,
    search
)
from src.rag import generate_answer


# Load textbook
text = load_pdf(
    "data/12th_Chemistry_Vol-1_EM_Text.pdf"
)

# Create chunks
chunks = create_chunks(text)

print(f"\nTotal Chunks: {len(chunks)}")

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Build FAISS index
index = build_index(embeddings)

# Student question
question = "What is metallurgy?"

# Convert question to embedding
query_embedding = model.encode(question)

# Retrieve relevant chunks
results = search(
    query_embedding,
    index,
    chunks,
    k=3
)

# Combine retrieved chunks into context
context = "\n\n".join(results)

# Generate final answer using Gemini
answer = generate_answer(
    context,
    question
)

# Display results
print("\nQuestion:")
print(question)

print("\nRetrieved Chunks:")

for i, chunk in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 50)
    print(chunk[:500])

print("\n" + "=" * 70)

print("\nGenerated Answer:\n")
print(answer)

print("\n" + "=" * 70)