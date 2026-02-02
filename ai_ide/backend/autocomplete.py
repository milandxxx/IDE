from fastapi import APIRouter
from ollama import ollama_generate

router = APIRouter(prefix="/autocomplete")

@router.post("/")
def autocomplete(code: str, language: str):
    prompt = f"Complete {language} code:\n{code}"
    return {"suggestion": ollama_generate(prompt)}