from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

pages = load_pdf("data/12th_Chemistry_Vol-1_EM_Text.pdf")
chunks = create_chunks(pages)

texts = [chunk["text"] for chunk in chunks]

print(type(texts))
print(type(texts[0]))
print(texts[0][:100])

embeddings = model.encode(
    texts[:5],   # only first 5 chunks
    convert_to_numpy=True
)

print(embeddings.shape)