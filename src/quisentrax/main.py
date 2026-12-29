from fastapi import FastAPI

from .api.dependencies import get_settings

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    description=settings.description,
    version=settings.version,
)

@app.get("/health")
def get_health():
    return {"status": "ok"}
