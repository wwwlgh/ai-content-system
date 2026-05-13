from fastapi import FastAPI
from app.api.content_api import router

app = FastAPI(
    title="AI Content System"
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "AI Multi-Agent Content System Running"
    }
