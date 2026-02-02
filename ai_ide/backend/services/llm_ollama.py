import requests

def call(messages):
    prompt = "\n".join(m["content"] for m in messages)
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model":"deepseek-coder","prompt":prompt,"stream":False}
    )
    return r.json()["response"]
