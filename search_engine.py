import numpy as np
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from rank_bm25 import BM25Okapi
import faiss


def extract_text(file):
    """Extract text from TXT or PDF file."""
    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        return "\n".join(page.extract_text() or "" for page in reader.pages), file.name
    else:
        return file.read().decode("utf-8"), file.name


def build_index(uploaded_files):
    """Chunk documents, build BM25 + FAISS index."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    documents = []

    for file in uploaded_files:
        text, source = extract_text(file)
        chunks = splitter.split_text(text)
        for chunk in chunks:
            documents.append({"text": chunk, "source": source})

    # BM25 index
    tokenized = [doc["text"].lower().split() for doc in documents]
    bm25 = BM25Okapi(tokenized)

    # FAISS index
    embeddings_model = OpenAIEmbeddings(model="text-embedding-3-small")
    texts = [doc["text"] for doc in documents]
    vectors = np.array(embeddings_model.embed_documents(texts), dtype="float32")

    faiss.normalize_L2(vectors)
    dim = vectors.shape[1]
    faiss_index = faiss.IndexFlatIP(dim)  # Inner product = cosine after normalization
    faiss_index.add(vectors)

    index = {
        "bm25": bm25,
        "faiss": faiss_index,
        "embeddings_model": embeddings_model,
        "vectors": vectors
    }

    return index, documents


def hybrid_search(query: str, index: dict, documents: list, alpha: float = 0.5, top_k: int = 5):
    """
    Hybrid search combining BM25 + Vector scores.
    alpha=0 → pure BM25, alpha=1 → pure Vector, 0.5 → balanced
    """
    bm25 = index["bm25"]
    faiss_index = index["faiss"]
    embeddings_model = index["embeddings_model"]

    # BM25 scores
    tokenized_query = query.lower().split()
    bm25_scores = np.array(bm25.get_scores(tokenized_query), dtype="float32")
    # Normalize BM25 to [0, 1]
    if bm25_scores.max() > 0:
        bm25_scores = bm25_scores / bm25_scores.max()

    # Vector scores
    query_vec = np.array(embeddings_model.embed_query(query), dtype="float32").reshape(1, -1)
    faiss.normalize_L2(query_vec)
    vector_scores_raw, indices = faiss_index.search(query_vec, len(documents))
    vector_scores = np.zeros(len(documents), dtype="float32")
    for score, idx in zip(vector_scores_raw[0], indices[0]):
        if idx >= 0:
            vector_scores[idx] = float(score)
    # Normalize vector to [0, 1]
    if vector_scores.max() > 0:
        vector_scores = vector_scores / vector_scores.max()

    # Combine scores
    hybrid_scores = (1 - alpha) * bm25_scores + alpha * vector_scores

    # Get top-k results
    top_indices = np.argsort(hybrid_scores)[::-1][:top_k]

    results = []
    for idx in top_indices:
        results.append({
            "text": documents[idx]["text"],
            "source": documents[idx]["source"],
            "score": float(hybrid_scores[idx]),
            "bm25_score": float(bm25_scores[idx]),
            "vector_score": float(vector_scores[idx])
        })

    return results
