from fastapi import FastAPI
from app.core.config import settings
from google import genai
from app.schemas.article import Article

client = genai.Client(api_key=settings.GEMINI_API_KEY)

app = FastAPI(
    title = settings.APP_NAME,
)

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/test-gemini")
def test_gemini():
    interaction = client.interactions.create(
        model="gemini-3.7-flash",
        input="Write an article for moringa (Drumstick)",
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Article.model_json_schema()
        },
    )
    article = Article.model_validate_json(interaction.output_text)
    
    return{
        "gemini_response":article
    }