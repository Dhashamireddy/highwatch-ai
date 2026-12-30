
import numpy as np
from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL


# Load the model only once
_model = None


def get_model():
    global _model

    if _model is None:
        print("Loading embedding model...")
        _model = SentenceTransformer(EMBEDDING_MODEL)

    return _model


def generate_embeddings(texts):
    """
    Convert multiple text chunks into numerical vectors.
    """

    if not texts:
        return np.empty((0, 384), dtype=np.float32)

    model = get_model()

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings.astype(np.float32)


def generate_query_embedding(query):
    """
    Convert a user question into a numerical vector.
    """

    model = get_model()

    embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embedding[0].astype(np.float32)
