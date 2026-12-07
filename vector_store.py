import faiss
import streamlit as st

from embeddings import embed_texts
from config import TOP_K


def initialize_store():

    if "faiss_index" not in st.session_state:

        st.session_state.faiss_index = None
        st.session_state.chunks = []


def build_or_update_index(chunks: list):

    initialize_store()

    # Identify already indexed chunks
    existing = {
        chunk["chunk_id"]
        for chunk in st.session_state.chunks
    }

    new_chunks = []

    # Avoid duplicate chunks
    for chunk in chunks:

        if chunk["chunk_id"] not in existing:

            new_chunks.append(chunk)
            existing.add(chunk["chunk_id"])

    if not new_chunks:
        return

    # Extract text from document chunks
    texts = [
        chunk["text"]
        for chunk in new_chunks
    ]

    # Generate embeddings
    vectors = embed_texts(texts)

    # Create FAISS index if not available
    if st.session_state.faiss_index is None:

        dimension = vectors.shape[1]

        st.session_state.faiss_index = (
            faiss.IndexFlatIP(dimension)
        )

    # Add vectors to FAISS
    st.session_state.faiss_index.add(vectors)

    # Store corresponding document metadata
    st.session_state.chunks.extend(new_chunks)


def search(query: str, k: int = TOP_K) -> list:

    initialize_store()

    index = st.session_state.faiss_index

    if index is None or index.ntotal == 0:
        return []

    if not query.strip() or k <= 0:
        return []

    # Convert user question into an embedding
    query_vector = embed_texts([query])

    k = min(k, index.ntotal)

    # Retrieve most relevant document chunks
    scores, indices = index.search(
        query_vector,
        k
    )

    results = []

    for score, position in zip(
        scores[0], indices[0]
    ):

        if position < 0:
            continue

        chunk = dict(
            st.session_state.chunks[position]
        )

        chunk["score"] = float(score)

        results.append(chunk)

    return results


def get_all_chunks():

    initialize_store()

    return list(st.session_state.chunks)


def clear_index():

    st.session_state.faiss_index = None
    st.session_state.chunks = []
