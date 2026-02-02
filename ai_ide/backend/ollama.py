import requests

def ollama_generate(prompt):
    res = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "deepseek-coder",
            "prompt": prompt,
            "stream": False
        }
    )
    return res.json()["response"]