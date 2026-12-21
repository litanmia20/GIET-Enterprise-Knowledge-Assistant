from ingestion.ingestion_manager import generate_document_id
from database.database_manager import get_all_documents
from vectorstore.chroma_store import get_vector_store

file_path = "data/documents/test_delete.txt"

# Generate the original document ID
document_id = generate_document_id(file_path)

print("\n--- SQLite Verification ---")

documents = get_all_documents()

sqlite_found = any(
    doc["document_id"] == document_id
    for doc in documents
)

print("Document exists in SQLite:", sqlite_found)

print("\n--- ChromaDB Verification ---")

vector_store = get_vector_store()

result = vector_store._collection.get(
    where={"document_id": document_id},
    include=["metadatas"]
)

vector_count = len(result["ids"])

print("Remaining Vector Chunks:", vector_count)

if not sqlite_found and vector_count == 0:
    print("\nSUCCESS: Document deleted from both databases.")
else:
    print("\nWARNING: Deletion verification needs investigation.")