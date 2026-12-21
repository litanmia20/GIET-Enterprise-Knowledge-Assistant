# GIET Enterprise Knowledge Intelligence Assistant

### An AI-Powered Multilingual RAG System for Intelligent Document Retrieval and Question Answering

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green.svg)](https://www.langchain.com/)
[![ChromaDB](https://img.shields.io/badge/Vector%20Database-ChromaDB-orange.svg)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-To%20Be%20Determined-lightgrey.svg)]()

## 1. Project Overview

**GIET Enterprise Knowledge Intelligence Assistant** is an AI-powered document question-answering system built using Retrieval-Augmented Generation (RAG).

The application allows users to upload organizational documents and ask questions about their content using natural language.

Instead of manually searching through multiple documents, users can retrieve relevant information through an interactive AI-powered interface.

The system combines document processing, semantic embeddings, vector search, database management, and a locally running Large Language Model.

## 2. Key Features

- Upload and process PDF, DOCX, and TXT documents.
- Extract and split document text into manageable chunks.
- Generate semantic embeddings using BAAI/bge-m3.
- Store and retrieve document vectors using ChromaDB.
- Maintain document metadata using SQLite.
- Generate answers using Ollama and Llama 3.1 (8B).
- Ask questions through a Streamlit-based chat interface.
- Maintain conversational context within a chat session.
- Manage uploaded documents.
- Delete document records and associated vector chunks.
- Support multilingual embedding workflows, including Bangla and English.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| RAG Framework | LangChain |
| Large Language Model | Llama 3.1 (8B) |
| Local LLM Runtime | Ollama |
| Embedding Model | BAAI/bge-m3 |
| Vector Database | ChromaDB |
| Metadata Database | SQLite |
| Document Processing | PyPDF, python-docx |
| Data Processing | Pandas, NumPy |

## 4. System Workflow

1. User uploads a document.
2. The document loader extracts its text.
3. The text splitter divides the content into chunks.
4. The embedding engine converts chunks into vectors.
5. ChromaDB stores the vector representations.
6. SQLite maintains document metadata.
7. The user submits a question.
8. The retriever searches for relevant document chunks.
9. The LLM generates an answer using the retrieved context.
10. The answer is displayed in the Streamlit interface.

## 5. Project Structure

```text
GIET-Enterprise-Knowledge-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── config/
├── core/
├── database/
├── embeddings/
├── ingestion/
├── llm/
├── rag/
├── retrieval/
├── security/
├── tests/
└── vectorstore/
```

## 6. Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- Ollama
- Llama 3.1 (8B) model

### Step 1: Clone the Repository

```bash
git clone https://github.com/litanmia20/GIET-Enterprise-Knowledge-Assistant.git

cd GIET-Enterprise-Knowledge-Assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Install the LLM

Install Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.1:8b
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## 7. Embedding Engine Test

Run the embedding test:

```bash
python test_embedding_engine.py
```

This test checks embedding generation and basic multilingual vector properties.

## 8. Development Status

The project is under active development.

| Module | Status |
|---|---|
| Streamlit Chat Interface | Completed |
| SQLite Integration | Implemented |
| Document Management | Implemented and tested |
| Embedding Engine | Initial tests completed |
| RAG Retrieval Optimization | In Progress |
| Multilingual Evaluation | In Progress |
| Security Testing | Planned |
| Docker Deployment | Planned |
| Documentation and Portfolio | In Progress |

## 9. Future Improvements

- Improve retrieval relevance and ranking.
- Build a comprehensive Bangla-English evaluation dataset.
- Implement systematic RAG evaluation.
- Strengthen application security.
- Add Docker-based deployment.
- Improve performance and scalability.
- Expand automated testing and documentation.

## 10. Developer

**Liton Mahmud**  
AI Engineering | Data Science | RAG Systems

**GIET AI Solution**

*Transforming Data into Intelligence, and Intelligence into Business Solutions.*

---

**Note:** This project is an ongoing AI engineering and RAG development initiative. Features and implementation details may evolve as development progresses.