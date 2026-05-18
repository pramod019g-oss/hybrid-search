# 🔍 Hybrid Search Engine (BM25 + Vector)

AI-powered search engine combining **BM25 keyword search** and **semantic vector search** for best-of-both-worlds retrieval accuracy.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FAISS](https://img.shields.io/badge/FAISS-Vector_Search-orange)
![BM25](https://img.shields.io/badge/BM25-Keyword_Search-green)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35-red)

## 🚀 Features

- 📄 Upload TXT or PDF documents
- ⚖️ Adjustable BM25 ↔ Vector weight slider
- 📊 Shows individual BM25, Vector, and Hybrid scores per result
- ⚡ Fast FAISS cosine similarity search
- 🔤 BM25Okapi for precise keyword matching

## 🧠 What You Learn

| Topic | Concept |
|-------|---------|
| BM25 | Term frequency keyword search |
| Vector Search | Semantic similarity with FAISS |
| Hybrid Retrieval | Combining BM25 + vector scores |
| Score Normalization | Merging scores from different scales |
| Reranking | Alpha weighting for tunable retrieval |

## 💡 How It Works

```
Query
  ├── BM25Okapi → keyword score (0–1)
  └── OpenAI Embeddings → FAISS cosine score (0–1)
          ↓
  Hybrid Score = (1-alpha) × BM25 + alpha × Vector
          ↓
  Top-K results ranked by hybrid score
```

## ⚙️ Setup

```bash
git clone https://github.com/pramod019g-oss/hybrid-search.git
cd hybrid-search
pip install -r requirements.txt
cp .env.example .env
# Add your OpenAI API key to .env
streamlit run app.py
```

## 📁 Project Structure

```
hybrid-search/
├── app.py            # Streamlit UI
├── search_engine.py  # BM25 + FAISS hybrid search logic
├── requirements.txt
├── .env.example
└── README.md
```

## 🗺️ Part of 30 AI Projects Series

**Project 5/30** in the [AI Engineer Projects](https://github.com/pramod019g-oss) series.

| # | Project | Topic |
|---|---------|-------|
| 01 | [Resume Analyzer](https://github.com/pramod019g-oss/resume-analyzer) | Prompt engineering |
| 02 | [YouTube Summarizer](https://github.com/pramod019g-oss/youtube-summarizer) | Summarization |
| 03 | [PDF Chat RAG](https://github.com/pramod019g-oss/pdf-chat-rag) | Basic RAG |
| 04 | [Multi-Doc RAG](https://github.com/pramod019g-oss/multi-doc-rag) | Multi-source RAG |
| 05 | Hybrid Search ← you are here | BM25 + Vector retrieval |
