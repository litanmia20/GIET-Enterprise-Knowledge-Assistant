
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: Document Loader

Purpose:
Extract text from PDF, DOCX and TXT documents.
"""

from pathlib import Path

from pypdf import PdfReader
from docx import Document as DocxDocument
from langchain_core.documents import Document


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def load_pdf(file_path: str) -> list[Document]:
    """Extract text from a PDF document."""

    reader = PdfReader(file_path)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text.strip(),
                    metadata={
                        "source": str(file_path),
                        "file_type": "pdf",
                        "page": page_number,
                    },
                )
            )

    return documents


def load_docx(file_path: str) -> list[Document]:
    """Extract text from a DOCX document."""

    doc = DocxDocument(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    if not text.strip():
        return []

    return [
        Document(
            page_content=text,
            metadata={
                "source": str(file_path),
                "file_type": "docx",
            },
        )
    ]


def load_txt(file_path: str) -> list[Document]:
    """Extract text from a TXT document."""

    path = Path(file_path)

    text = path.read_text(encoding="utf-8-sig")

    if not text.strip():
        return []

    return [
        Document(
            page_content=text.strip(),
            metadata={
                "source": str(file_path),
                "file_type": "txt",
            },
        )
    ]


def load_document(file_path: str) -> list[Document]:
    """
    Load a supported document and return LangChain Documents.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not path.is_file():
        raise ValueError(f"Not a file: {file_path}")

    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    if extension == ".pdf":
        return load_pdf(str(path))

    if extension == ".docx":
        return load_docx(str(path))

    if extension == ".txt":
        return load_txt(str(path))

    return []
