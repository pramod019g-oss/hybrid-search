import streamlit as st
from dotenv import load_dotenv
from search_engine import build_index, hybrid_search

load_dotenv()

st.set_page_config(page_title="Hybrid Search Engine", page_icon="🔍", layout="wide")
st.title("🔍 Hybrid Search Engine")
st.caption("BM25 keyword search + Vector semantic search combined")

if "index" not in st.session_state:
    st.session_state.index = None
if "documents" not in st.session_state:
    st.session_state.documents = []

# Sidebar
with st.sidebar:
    st.header("📂 Load Documents")
    uploaded_files = st.file_uploader("Upload TXT or PDF files", type=["txt", "pdf"], accept_multiple_files=True)

    st.markdown("---")
    st.subheader("⚙️ Search Settings")
    alpha = st.slider("BM25 ↔ Vector weight", 0.0, 1.0, 0.5, 0.1,
                      help="0 = pure BM25, 1 = pure Vector, 0.5 = balanced")
    top_k = st.slider("Number of results", 1, 10, 5)

    if uploaded_files and st.button("🔄 Build Index", use_container_width=True):
        with st.spinner("Building search index..."):
            index, docs = build_index(uploaded_files)
            st.session_state.index = index
            st.session_state.documents = docs
        st.success(f"✅ Indexed {len(docs)} chunks")

# Search
query = st.text_input("🔎 Enter your search query", placeholder="e.g. machine learning applications in healthcare")

if query:
    if not st.session_state.index:
        st.warning("Please upload documents and build the index first.")
    else:
        with st.spinner("Searching..."):
            results = hybrid_search(
                query,
                st.session_state.index,
                st.session_state.documents,
                alpha=alpha,
                top_k=top_k
            )

        st.markdown(f"### Results for: *{query}*")
        st.caption(f"BM25 weight: {1-alpha:.1f} | Vector weight: {alpha:.1f}")

        for i, res in enumerate(results, 1):
            with st.expander(f"**#{i}** — Score: {res['score']:.4f} | Source: {res['source']}"):
                st.markdown(res["text"])
                col1, col2, col3 = st.columns(3)
                col1.metric("Hybrid Score", f"{res['score']:.4f}")
                col2.metric("BM25 Score", f"{res['bm25_score']:.4f}")
                col3.metric("Vector Score", f"{res['vector_score']:.4f}")
