
"""
GIET Enterprise Knowledge Intelligence Assistant
Main Application

Frontend: Streamlit
LLM: Ollama + Llama 3.1
Embedding: BAAI/bge-m3
Vector Database: ChromaDB
"""

import streamlit as st
from database.database_manager import get_all_documents
from ingestion.ingestion_manager import ingest_document
from rag.rag_pipeline import ask_question
from ingestion.ingestion_manager import (
    ingest_document,
    delete_ingested_document
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="GIET Enterprise Knowledge Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🧠 GIET Enterprise Knowledge Assistant")

st.caption(
    "An AI-Powered Multilingual RAG System "
    "for Intelligent Document Retrieval and Question Answering"
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.header("⚙️ System Information")

    st.success("Ollama + Llama 3.1")

    st.info("Embedding: BAAI/bge-m3")

    st.info("Vector Database: ChromaDB")

    st.info("Framework: LangChain")

    st.divider()

    st.subheader("📁 Supported Documents")

    st.write("- PDF")
    st.write("- DOCX")
    st.write("- TXT")


# ==========================================
# DOCUMENT UPLOAD SECTION
# ==========================================

st.header("📂 Document Management")

uploaded_files = st.file_uploader(
    "Upload your enterprise documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)


if st.button(
    "🚀 Process Documents",
    disabled=not uploaded_files
):

    for uploaded_file in uploaded_files:

        try:

            with st.spinner(
                f"Processing {uploaded_file.name}..."
            ):

                # Save uploaded file temporarily
                from pathlib import Path

                document_path = (
                    Path("data/documents")
                    / uploaded_file.name
                )

                document_path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )

                document_path.write_bytes(
                    uploaded_file.getvalue()
                )

                # Ingest document
                result = ingest_document(
                    str(document_path)
                )

            st.success(
                f"Successfully processed: "
                f"{result['file_name']}"
            )

            st.write(
                f"Total Chunks: {result['total_chunks']}"
            )

        except Exception as error:

            st.error(
                f"Failed to process "
                f"{uploaded_file.name}: {error}"
            )


st.divider()


# ==========================================
# DOCUMENT MANAGEMENT DASHBOARD
# ==========================================

st.divider()

st.header("📁 Document Management")

try:

    documents = get_all_documents()

    if documents:

        # Dashboard Metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Documents",
                len(documents)
            )

        with col2:
            total_chunks = sum(
                doc["total_chunks"] for doc in documents
            )

            st.metric(
                "Total Chunks",
                total_chunks
            )

        with col3:
            active_documents = sum(
                1 for doc in documents
                if doc["status"] == "active"
            )

            st.metric(
                "Active Documents",
                active_documents
            )

        # Uploaded Documents
        st.subheader("Uploaded Documents")

        for doc in documents:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(
                        f"**📄 {doc['file_name']}**"
                    )

                    st.caption(
                        f"Type: {doc['file_type'].upper()} | "
                        f"Chunks: {doc['total_chunks']} | "
                        f"Status: {doc['status'].title()}"
                    )

                    st.caption(
                        f"Uploaded: {doc['uploaded_at']}"
                    )

                with col2:

                    with st.popover("🗑️ Delete"):

                        st.warning(
                            f"Are you sure you want to delete "
                            f"{doc['file_name']}?"
                        )

                        confirm_delete = st.checkbox(
                            "I confirm this deletion",
                            key=f"confirm_{doc['document_id']}"
                        )

                        if st.button(
                            "Confirm Delete",
                            key=f"delete_{doc['document_id']}",
                            disabled=not confirm_delete,
                            type="primary"
                        ):

                            try:

                                result = delete_ingested_document(
                                    doc["document_id"]
                                )

                                st.success(
                                    f"{result['file_name']} "
                                    "deleted successfully."
                                )

                                st.rerun()

                            except Exception as error:

                                st.error(
                                    f"Deletion failed: {error}"
                                )

    else:

        st.info(
            "No documents found. Please upload a document."
        )

except Exception as error:

    st.error(
        f"Unable to load documents: {error}"
    )

# ==========================================
# CHAT HISTORY & QUESTION ANSWERING SECTION
# ==========================================

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


st.header("💬 Ask Your Documents")

# Clear Chat Button
col1, col2 = st.columns([5, 1])

with col2:
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# Chat Input
question = st.chat_input(
    "Ask a question about your documents..."
)


# Process New Question
if question:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    try:

        with st.spinner(
            "Searching documents and generating answer..."
        ):

            result = ask_question(question)

        # Prepare source information
        sources = []

        for document in result["source_documents"]:

            sources.append(
                {
                    "content": document.page_content,
                    "metadata": document.metadata
                }
            )

        # Save AI response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": result["answer"],
                "sources": sources
            }
        )

    except Exception as error:

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": f"An error occurred: {error}",
                "sources": []
            }
        )


# ==========================================
# DISPLAY CONVERSATION HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        # Display Retrieved Sources
        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("📚 Retrieved Sources"):

                    for index, source in enumerate(
                        sources,
                        start=1
                    ):

                        st.markdown(
                            f"**Source {index}**"
                        )

                        st.write(source["content"])

                        st.json(source["metadata"])


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "GIET AI Solution | Enterprise Knowledge Intelligence Assistant"
)
