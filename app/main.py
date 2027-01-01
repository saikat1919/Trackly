from fastapi import FastAPI, Depends
from sqlalchemy import text
from app.core.config import Settings, get_settings
from app.db.session import SessionDep
app = FastAPI(title=get_settings().APP_NAME)

@app.get("/health")
async def app_health_check(settings: Settings = Depends(get_settings)) -> dict[str, str]:
    return {"status": "ok", "app": settings.APP_NAME}

@app.get("/db/health")
async def db_health_check(session: SessionDep) -> dict[str, str]:
    result = await session.execute(text("SELECT version();"))
    return {
        "database": "connected",
        "version": result.scalar_one(),
        "status": "ok",
    }