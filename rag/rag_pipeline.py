
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: RAG Pipeline

Purpose:
Connect Retrieval, Prompt Engineering and LLM
to generate context-grounded answers.
"""

from retrieval.retriever import (
    retrieve_documents,
    format_retrieved_context
)

from rag.prompt_template import create_rag_prompt
from llm.llm_engine import get_llm


def ask_question(
    question: str,
    top_k: int = 3
) -> dict:
    """
    Execute the complete RAG pipeline.

    Steps:
    1. Retrieve relevant document chunks.
    2. Format retrieved context.
    3. Create RAG prompt.
    4. Generate answer using Llama 3.1.
    5. Return answer and source documents.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant documents
    retrieved_docs = retrieve_documents(
        query=question,
        top_k=top_k
    )

    # Step 2: Prepare context
    context = format_retrieved_context(
        retrieved_docs
    )

    # Step 3: Create RAG prompt
    prompt = create_rag_prompt(
        context=context,
        question=question
    )

    # Step 4: Generate LLM response
    llm = get_llm()
    response = llm.invoke(prompt)

    # Step 5: Return answer and sources
    return {
        "question": question,
        "answer": response.content,
        "source_documents": retrieved_docs
    }
