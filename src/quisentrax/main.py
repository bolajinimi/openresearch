from fastapi import FastAPI

from .api.dependencies import SettingsDep, get_settings

settings: SettingsDep = get_settings()
app = FastAPI(
    title=settings.app_name,
    description=settings.description,
    version=settings.version,
)

print(
    f"Starting {settings.app_name} v{settings.version} in {settings.environment} mode."
)


@app.get("/health")
def get_health():
    return {"status": "ok"}
