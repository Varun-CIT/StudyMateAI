def create_chunks(pages_text, chunk_size=500):

    chunks = []

    print("Total pages received:", len(pages_text))

    for page in pages_text:

        print("Page object:", page)

        if not isinstance(page, dict):
            continue

        text = page.get("text", "")

        if not text or len(text.strip()) == 0:
            continue

        page_num = page.get("page", 0)

        for i in range(0, len(text), chunk_size):

            chunk_text = text[i:i + chunk_size]

            chunks.append({
                "text": chunk_text,
                "page": page_num
            })

    print("Total chunks created:", len(chunks))

    return chunks