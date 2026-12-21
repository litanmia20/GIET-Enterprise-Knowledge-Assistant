
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: Document Ingestion Manager

Purpose:
Manage document loading, chunking and storage
with duplicate document prevention.
"""

from pathlib import Path

from ingestion.document_loader import load_document
from ingestion.text_splitter import chunk_documents

from database.database_manager import (
    save_document_record,
    get_all_documents,
    delete_document_record
)

from vectorstore.chroma_store import (
    replace_document,
    generate_document_id,
    delete_document as delete_vector_document
)

def ingest_document(
    file_path: str,
    chunk_size: int = 800,
    chunk_overlap: int = 150
) -> dict:
    """
    Process a document and store its chunks in ChromaDB.
    """

    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    # Step 1: Generate a unique document ID
    document_id = generate_document_id(
        str(path)
    )

    # Step 2: Load document
    documents = load_document(str(path))

    if not documents:
        raise ValueError(
            "No readable text found in the document."
        )

    # Step 3: Split document into chunks
    chunks = chunk_documents(
        documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    if not chunks:
        raise ValueError(
            "Document chunking produced no results."
        )

    # Step 4: Replace existing chunks
    stored_ids = replace_document(
        documents=chunks,
        document_id=document_id
    )
    # Save document information in SQLite
    save_document_record(
        document_id=document_id,
        file_name=path.name,
        file_path=str(path),
        file_type=path.suffix.lower().lstrip("."),
        total_chunks=len(stored_ids)
    )
    return {
        "file_name": path.name,
        "document_id": document_id,
        "total_documents": len(documents),
        "total_chunks": len(chunks),
        "stored_chunks": len(stored_ids),
        "status": "success"
    }

def delete_ingested_document(
    document_id: str,
    delete_source_file: bool = False
) -> dict:
    """
    Delete a document from ChromaDB and SQLite.

    Optionally delete the original uploaded file.
    """

    if not document_id or not document_id.strip():
        raise ValueError("Document ID cannot be empty.")

    # Find the document record
    documents = get_all_documents()

    document = next(
        (
            item for item in documents
            if item["document_id"] == document_id
        ),
        None
    )

    if document is None:
        raise ValueError("Document not found in SQLite.")

    # Delete all chunks from ChromaDB
    delete_vector_document(document_id)

    # Delete metadata from SQLite
    deleted = delete_document_record(document_id)

    if not deleted:
        raise RuntimeError("Unable to delete document record.")

    # Optionally delete the original uploaded file
    file_deleted = False

    if delete_source_file:
        from pathlib import Path

        upload_directory = Path("data/documents").resolve()
        file_path = Path(document["file_path"]).resolve()

        # Only allow deletion inside the upload directory
        if file_path.parent != upload_directory:
            raise ValueError(
                "File is outside the permitted upload directory."
            )

        if file_path.is_file():
            file_path.unlink()
            file_deleted = True

    return {
        "document_id": document_id,
        "file_name": document["file_name"],
        "database_deleted": True,
        "vector_chunks_deleted": True,
        "source_file_deleted": file_deleted,
        "status": "success"
    }
