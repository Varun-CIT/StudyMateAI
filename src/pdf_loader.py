import fitz  # PyMuPDF


def load_pdf(file_path):
    doc = fitz.open(file_path)

    pages_text = []

    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text = page.get_text()

        pages_text.append({
            "page": page_num + 1,
            "text": text
        })

    return pages_text