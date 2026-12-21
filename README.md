# GIET Enterprise Knowledge Intelligence Assistant

### An AI-Powered Multilingual RAG System for Intelligent Document Retrieval and Question Answering

## Project Overview

This is an AI-powered RAG application that retrieves information from organizational documents and generates context-aware answers.

## Key Features

- PDF, DOCX and TXT document support
- Automatic document processing
- Multilingual embeddings using BAAI/bge-m3
- Semantic search with ChromaDB
- SQLite document management
- Llama 3.1 integration through Ollama
- Interactive Streamlit chat interface
- Document upload and deletion

## Technology Stack

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.1 (8B)
- BAAI/bge-m3
- ChromaDB
- SQLite

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the LLM:

```bash
ollama pull llama3.1:8b
```

## Run Application

```bash
python -m streamlit run app.py
```

## Testing

```bash
python test_embedding_engine.py
```

## Project Status

Active Development

## Developed By

**Liton Mahmud**

GIET AI Solution
