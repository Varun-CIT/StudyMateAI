import streamlit as st
import os

from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from src.embeddings import generate_embeddings, model
from src.retriever import build_index, search
from src.rag import generate_answer

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

# ----------------------------
# Clean UI Styling
# ----------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #eef2ff 0%, #f8fafc 100%);
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: 800;
    color: #1e3a8a;
}

.subtitle {
    text-align: center;
    color: #475569;
    margin-bottom: 25px;
}

.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.stChatMessage {
    background-color: rgba(255,255,255,0.7);
    border-radius: 12px;
    padding: 8px;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown('<div class="title">📚 StudyMate AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Ask anything from your uploaded document</div>', unsafe_allow_html=True)

st.markdown("---")

# ----------------------------
# Session State
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "processed_file" not in st.session_state:
    st.session_state.processed_file = None

# ----------------------------
# Upload Section
# ----------------------------
uploaded_file = st.file_uploader("📄 Upload your PDF", type=["pdf"])

if uploaded_file:

    if uploaded_file.name != st.session_state.processed_file:

        os.makedirs("data", exist_ok=True)
        file_path = os.path.join("data", uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        with st.spinner("Processing document..."):

            pages_text = load_pdf(file_path)
            chunks = create_chunks(pages_text)

            if len(chunks) == 0:
                st.error("No readable text found in document.")
                st.stop()

            embeddings = generate_embeddings(chunks)
            index = build_index(embeddings)

            st.session_state.index = index
            st.session_state.chunks = chunks
            st.session_state.processed_file = uploaded_file.name

        st.success("Document processed successfully!")

        st.markdown(f"""
        <div class="card">
            <b>📄 Pages:</b> {len(pages_text)} <br>
            <b>✂️ Chunks:</b> {len(chunks)} <br>
            <b>🧠 Embeddings:</b> {len(embeddings)}
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# Chat Section
# ----------------------------
if st.session_state.index is not None:

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    question = st.chat_input("Ask your question...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        query_embedding = model.encode(
            str(question),
            convert_to_numpy=True
        )

        results = search(
            query_embedding,
            st.session_state.index,
            st.session_state.chunks,
            k=6
        )

        context = "\n\n".join(
            r["text"] if isinstance(r, dict) else str(r)
            for r in results
        )

        answer = generate_answer(context, question)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.write(answer)

        with st.expander("📄 Sources"):
            for i, r in enumerate(results):
                text = r["text"] if isinstance(r, dict) else str(r)

                st.write(text[:300])
                st.divider()

else:
    st.info("📌 Upload a PDF to start chatting.")