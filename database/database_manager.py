
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: SQLite Database Manager

Purpose:
Initialize and manage the SQLite database.
"""

import sqlite3
from pathlib import Path


# Database Configuration
DATABASE_PATH = Path("data/giet_database.db")


def get_connection():
    """
    Create and return a SQLite database connection.
    """

    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Create the required database tables.
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Documents Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                document_id TEXT PRIMARY KEY,
                file_name TEXT NOT NULL,
                file_path TEXT NOT NULL,
                file_type TEXT,
                total_chunks INTEGER DEFAULT 0,
                uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'active'
            )
        """)

        # Chat Messages Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                sources TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Database Index
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_chat_session
            ON chat_messages(session_id)
        """)

        connection.commit()

        print("GIET Database initialized successfully!")

    except sqlite3.Error as error:
        connection.rollback()
        raise error

    finally:
        connection.close()

def save_document_record(
    document_id: str,
    file_name: str,
    file_path: str,
    file_type: str,
    total_chunks: int
):
    """
    Save or update document information in SQLite.
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO documents (
                document_id,
                file_name,
                file_path,
                file_type,
                total_chunks,
                status
            )
            VALUES (?, ?, ?, ?, ?, 'active')

            ON CONFLICT(document_id)
            DO UPDATE SET
                file_name = excluded.file_name,
                file_path = excluded.file_path,
                file_type = excluded.file_type,
                total_chunks = excluded.total_chunks,
                status = 'active'
        """, (
            document_id,
            file_name,
            file_path,
            file_type,
            total_chunks
        ))

        connection.commit()

        return True

    except sqlite3.Error as error:
        connection.rollback()
        raise error

    finally:
        connection.close()

def get_all_documents():
    """
    Retrieve all active documents from SQLite.
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                document_id,
                file_name,
                file_path,
                file_type,
                total_chunks,
                uploaded_at,
                status
            FROM documents
            WHERE status = 'active'
            ORDER BY uploaded_at DESC
        """)

        documents = cursor.fetchall()

        return [dict(document) for document in documents]

    finally:
        connection.close()

def delete_document_record(document_id: str) -> bool:
    """
    Delete a document record from SQLite.
    """

    if not document_id.strip():
        raise ValueError("Document ID cannot be empty.")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM documents
            WHERE document_id = ?
        """, (document_id,))

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.Error as error:
        connection.rollback()
        raise error

    finally:
        connection.close()
