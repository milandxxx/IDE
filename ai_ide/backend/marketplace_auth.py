from fastapi import APIRouter, HTTPException
from jose import jwt

router = APIRouter(prefix="/marketplace")
SECRET = "CHANGE_ME"

def get_user(token: str):
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.get("/extensions")
def list_extensions(token: str):
    user = get_user(token)
    plan = user.get("plan", "free")

    base = [
        {"name": "basic-tools", "free": True}
    ]

    if plan == "pro":
        base.append({"name": "ai-refactor", "free": False})

    return base