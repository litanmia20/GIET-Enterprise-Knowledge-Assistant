
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: ChromaDB Vector Store

Purpose:
Store, retrieve and manage document chunks
with duplicate document prevention.
"""

import hashlib
from pathlib import Path

from langchain_chroma import Chroma
from langchain_core.documents import Document

from embeddings.embedding_engine import get_embedding_model


# Persistent Vector Database Configuration
CHROMA_DB_PATH = "data/chroma_db"
COLLECTION_NAME = "giet_enterprise_documents"


def get_vector_store() -> Chroma:
    """
    Initialize or connect to the persistent ChromaDB store.
    """

    Path(CHROMA_DB_PATH).mkdir(
        parents=True,
        exist_ok=True
    )

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embedding_model(),
        persist_directory=CHROMA_DB_PATH
    )


def generate_document_id(file_path: str) -> str:
    """
    Generate a unique and stable ID using file content.
    """

    file_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(
            lambda: file.read(65536),
            b""
        ):
            file_hash.update(block)

    return file_hash.hexdigest()


def delete_document(document_id: str) -> None:
    """
    Delete all chunks belonging to a document.
    """

    if not document_id.strip():
        raise ValueError("Document ID cannot be empty.")

    vector_store = get_vector_store()

    vector_store.delete(
        where={"document_id": document_id}
    )


def add_documents(
    documents: list[Document]
) -> list[str]:
    """
    Store document chunks in ChromaDB.
    """

    if not documents:
        return []

    vector_store = get_vector_store()

    return vector_store.add_documents(documents)


def replace_document(
    documents: list[Document],
    document_id: str
) -> list[str]:
    """
    Replace existing chunks of a document.
    """

    if not documents:
        return []

    if not document_id.strip():
        raise ValueError("Document ID cannot be empty.")

    vector_store = get_vector_store()

    # Remove previous chunks of this document
    vector_store.delete(
        where={"document_id": document_id}
    )

    # Attach document ID to every chunk
    for chunk in documents:
        chunk.metadata["document_id"] = document_id

    # Store updated chunks
    return vector_store.add_documents(documents)


def search_documents(
    query: str,
    k: int = 3
) -> list[Document]:
    """
    Retrieve relevant documents using semantic similarity.
    """

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    vector_store = get_vector_store()

    return vector_store.similarity_search(
        query,
        k=k
    )
