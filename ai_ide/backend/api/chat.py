from fastapi import APIRouter
from core.prompt import SYSTEM_PROMPT
from core.config import AI_MODE
from services import llm_openai, llm_ollama

router = APIRouter()

@router.post("/chat")
def chat(message: str):
    messages = [
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user","content":message}
    ]
    if AI_MODE == "offline":
        return {"reply": llm_ollama.call(messages)}
    return {"reply": llm_openai.call(messages)}
