from openai import OpenAI
from core.config import OPENAI_API_KEY, MODEL
client = OpenAI(api_key=OPENAI_API_KEY)

def call(messages):
    res = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3
    )
    return res.choices[0].message.content
