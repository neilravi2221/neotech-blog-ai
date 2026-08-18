from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title = settings.APP_NAME
    lifespan = lifespan
)

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/test-gemini")
def test_gemini():
    return{
        "status":False,
        
    }