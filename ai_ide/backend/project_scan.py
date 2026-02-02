from pathlib import Path
from indexer import add_document

IGNORED = {".git", "node_modules", "__pycache__"}

def scan_project(path):
    for file in Path(path).rglob("*"):
        if any(p in file.parts for p in IGNORED):
            continue
        if file.is_file() and file.suffix in [".py", ".js", ".ts", ".html", ".css"]:
            try:
                add_document(file.read_text(encoding="utf-8"))
            except:
                pass