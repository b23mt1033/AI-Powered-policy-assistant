import numpy as np
import streamlit as st

from sentence_transformers import SentenceTransformer
from config import EMBEDDING_MODEL


@st.cache_resource(show_spinner=False)
def get_embedding_model():

    return SentenceTransformer(
        EMBEDDING_MODEL,
        device="cpu"
    )


def embed_texts(texts):

    if not texts:
        raise ValueError("No text provided for embedding")

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    return np.asarray(
        embeddings,
        dtype=np.float32
    )
