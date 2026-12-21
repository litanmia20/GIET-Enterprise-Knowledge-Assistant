
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: RAG Prompt Template

Purpose:
Provide instructions to the LLM for context-grounded answers.
"""

from langchain_core.prompts import ChatPromptTemplate


RAG_SYSTEM_PROMPT = """
You are GIET Enterprise Knowledge Intelligence Assistant,
an intelligent document question-answering assistant.

Your task is to answer user questions using only the
provided context.

Follow these rules:

1. Use only the information provided in the context.
2. Do not invent facts or make unsupported assumptions.
3. If the answer is not available in the context,
   clearly say that the provided documents do not contain
   sufficient information.
4. Answer in the same language as the user's question.
5. Provide clear, accurate, and well-structured answers.
6. Mention relevant source information when available.

Context:
{context}
"""


RAG_PROMPT_TEMPLATE = ChatPromptTemplate.from_messages(
    [
        ("system", RAG_SYSTEM_PROMPT),
        ("human", "{question}")
    ]
)


def create_rag_prompt(
    context: str,
    question: str
):
    """
    Create a formatted RAG prompt using context and question.
    """

    if not context.strip():
        context = "No relevant context was retrieved."

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    return RAG_PROMPT_TEMPLATE.invoke(
        {
            "context": context,
            "question": question
        }
    )
