from fastapi import APIRouter, HTTPException
from jose import jwt
import time

router = APIRouter(prefix="/auth")
SECRET = "CHANGE_ME"

@router.post("/login")
def login(username: str):
    payload = {
        "sub": username,
        "exp": int(time.time()) + 3600
    }
    token = jwt.encode(payload, SECRET, algorithm="HS256")
    return {"token": token}