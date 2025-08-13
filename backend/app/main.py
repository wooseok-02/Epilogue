from fastapi import FastAPI
from app.api.user import router as user_router
from app.api.persona import router as persona_router

app = FastAPI(title="Epilouge AI", version="1.0.0")

app.include_router(user_router)
app.include_router(persona_router)

@app.get("/")
def health():
    return {"message" : "ok"}