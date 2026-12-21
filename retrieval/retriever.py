
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: Retrieval Engine

Purpose:
Retrieve relevant document chunks from ChromaDB.
"""

from langchain_core.documents import Document

from vectorstore.chroma_store import get_vector_store


def retrieve_documents(
    query: str,
    top_k: int = 3
) -> list[Document]:
    """
    Retrieve the most relevant document chunks.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query,
        k=top_k
    )

    return results


def format_retrieved_context(
    documents: list[Document]
) -> str:
    """
    Convert retrieved documents into an LLM-ready context.
    """

    if not documents:
        return "No relevant information found."

    context_parts = []

    for index, document in enumerate(documents, start=1):

        source = document.metadata.get(
            "source", "Unknown"
        )

        page = document.metadata.get(
            "page", "N/A"
        )

        context_parts.append(
            f"[Source {index}: {source}, Page: {page}]\n"
            f"{document.page_content}"
        )

    return "\n\n".join(context_parts)
