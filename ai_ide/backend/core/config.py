import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
AI_MODE = os.getenv("AI_MODE", "online")  # online | offline | hybrid
MODEL = "gpt-4o"
