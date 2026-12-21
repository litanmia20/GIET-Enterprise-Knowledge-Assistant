
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: Embedding Engine

Purpose:
Convert text into numerical vectors using BAAI/bge-m3.
"""

from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings


# Embedding Model Configuration
MODEL_NAME = "BAAI/bge-m3"


@lru_cache(maxsize=1)
def get_embedding_model() -> HuggingFaceEmbeddings:
    """
    Load and cache the BGE-M3 embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME,
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True,
            "batch_size": 32
        }
    )


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert multiple text strings into numerical vectors.
    """

    if not texts:
        return []

    model = get_embedding_model()

    return model.embed_documents(texts)


def generate_query_embedding(query: str) -> list[float]:
    """
    Convert a user query into a numerical vector.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    model = get_embedding_model()

    return model.embed_query(query)
