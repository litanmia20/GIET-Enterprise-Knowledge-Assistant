# GIET Enterprise Knowledge Intelligence Assistant
## System Architecture

This document describes the high-level architecture of the GIET Enterprise Knowledge Intelligence Assistant.

## 1. Architecture Diagram

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Interface]

    subgraph Ingestion["Document Ingestion Pipeline"]
        D[PDF / DOCX / TXT] --> L[Document Loader]
        L --> S[Text Splitter]
        S --> E[Embedding Engine - BAAI/bge-m3]
        E --> V[(ChromaDB)]
        L --> DB[(SQLite Metadata)]
    end

    subgraph Retrieval["Question Answering Pipeline"]
        UI --> Q[User Question]
        Q --> QE[Query Embedding]
        QE --> R[ChromaDB Retrieval]
        V --> R
        R --> C[Relevant Document Context]
        C --> P[RAG Prompt]
        P --> LLM[Ollama - Llama 3.1 8B]
        LLM --> A[Generated Answer]
        A --> UI
    end

    UI --> U
```

## 2. Architecture Components

| Component | Responsibility |
|---|---|
| Streamlit | User interface and chat interaction |
| Document Loader | Extracts text from uploaded documents |
| Text Splitter | Divides documents into smaller chunks |
| BAAI/bge-m3 | Generates semantic embeddings |
| ChromaDB | Stores and retrieves vector embeddings |
| SQLite | Maintains document metadata |
| RAG Pipeline | Connects retrieval with answer generation |
| Ollama | Runs the local language model |
| Llama 3.1 (8B) | Generates answers using retrieved context |

## 3. Document Ingestion Workflow

1. User uploads a document.
2. The document loader extracts its text.
3. The text splitter creates smaller chunks.
4. The embedding engine converts chunks into vectors.
5. ChromaDB stores the vectors.
6. SQLite stores document metadata.

## 4. Question Answering Workflow

1. User submits a question.
2. The embedding engine converts the question into a vector.
3. ChromaDB retrieves relevant document chunks.
4. The RAG pipeline prepares the context and prompt.
5. Ollama runs Llama 3.1 to generate an answer.
6. Streamlit displays the answer to the user.

## 5. Design Principles

- Local language model execution.
- Semantic document retrieval.
- Separation of vector storage and metadata management.
- Modular software architecture.
- Multilingual document understanding as a development goal.

---

**Project:** GIET Enterprise Knowledge Intelligence Assistant  
**Developer:** Liton Mahmud  
**Organization:** GIET AI Solution