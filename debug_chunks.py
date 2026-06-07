from src.pdf_loader import load_pdf
from src.chunker import create_chunks

pages = load_pdf("data/12th_Chemistry_Vol-1_EM_Text.pdf")
chunks = create_chunks(pages)

print(type(chunks))
print(type(chunks[0]))
print(chunks[0])

if isinstance(chunks[0], dict):
    print(type(chunks[0]["text"]))