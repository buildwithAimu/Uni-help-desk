import json

import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer

import config


@st.cache_resource
def load_store():
    model = SentenceTransformer(config.EMBED_MODEL)
    index = faiss.read_index(str(config.STORE_DIR / "index.faiss"))
    text = (config.STORE_DIR / "chunks.json").read_text(encoding="utf-8")
    chunks = json.loads(text)
    # Never serve staff-only documents
    if any(w in c["source"].lower() for c in chunks for w in ("faculty", "staff")):
        raise ValueError("Staff-only file found in the index. Rebuild it.")
    return model, index, chunks


def search(question):
    model, index, chunks = load_store()
    q = model.encode([question], normalize_embeddings=True,
                     convert_to_numpy=True).astype("float32")
    scores, ids = index.search(q, config.TOP_K)
    return [chunks[i] for s, i in zip(scores[0], ids[0])
            if i >= 0 and s >= config.MIN_SCORE]
