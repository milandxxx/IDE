from fastapi import APIRouter
from ollama import ollama_generate
from indexer import search

router = APIRouter(prefix="/autocomplete")

@router.post("/")
def autocomplete(code: str, language: str):
    context_chunks = search(code, k=3)
    context = "\n---\n".join(context_chunks)

    prompt = f'''
You are an AI coding assistant.

PROJECT CONTEXT:
{context}

CURRENT FILE ({language}):
{code}

Complete the code.
Return ONLY code.
'''
    suggestion = ollama_generate(prompt)
    return {"suggestion": suggestion}