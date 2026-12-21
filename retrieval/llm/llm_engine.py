
"""
GIET Enterprise Knowledge Intelligence Assistant
Module: LLM Engine

Purpose:
Connect Llama 3.1 with the application using LangChain and Ollama.
"""

from functools import lru_cache

from langchain_ollama import ChatOllama


MODEL_NAME = "llama3.1:8b"


@lru_cache(maxsize=1)
def get_llm() -> ChatOllama:
    """
    Initialize and cache the Llama 3.1 model.
    """

    return ChatOllama(
        model=MODEL_NAME,
        temperature=0.2,
        base_url="http://localhost:11434",
    )


def generate_response(prompt: str) -> str:
    """
    Generate an AI response using Llama 3.1.
    """

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content
