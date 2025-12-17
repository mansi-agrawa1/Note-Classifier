from fastapi import FastAPI
from app.apis.v1.routes import router as api_router
from app.core.config import settings
import uvicorn


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def health_check():
    return {"status": "ok", "message": "Voice Singing Coach API is up"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)