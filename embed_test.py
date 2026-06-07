from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [
    "Hello world",
    "This is a test",
    "Chemistry textbook"
]

embeddings = model.encode(
    texts,
    convert_to_numpy=True
)

print(embeddings.shape)