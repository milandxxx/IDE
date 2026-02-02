from fastapi import APIRouter
import requests
import zipfile
import io
from pathlib import Path

router = APIRouter(prefix="/marketplace")

EXT_DIR = Path("extensions")

@router.get("/list")
def list_extensions():
    return requests.get("https://example.com/extensions.json").json()

@router.post("/install")
def install(url: str):
    res = requests.get(url)
    zip_data = zipfile.ZipFile(io.BytesIO(res.content))
    zip_data.extractall(EXT_DIR)
    return {"status": "installed"}