from fastapi import FastAPI

from auth import router as auth_router
from autocomplete_plus import router as autocomplete_router
from marketplace_auth import router as market_router

app = FastAPI()

# 🔐 Auth
app.include_router(auth_router)

# 🤖 Autocomplete con indexador
app.include_router(autocomplete_router)

# 🧩 Marketplace + planes
app.include_router(market_router)

@app.get("/")
def root():
    return {"status": "AI IDE backend running"}
