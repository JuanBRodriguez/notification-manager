from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

import app.models
from app.core.config import settings
from app.db.database import get_db, engine, Base
from app.routers import auth_router
from app.routers import notifications_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    # Startup code
    yield
    # Shutdown code


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(auth_router, prefix="/api/v1")
app.include_router(notifications_router, prefix="/api/v1")


@app.get('/health')
def health_check(db: Session = Depends(get_db)) -> dict[str, str]:
    db.execute(text("SELECT 1"))
    return {"status": "ok", "app_name": settings.app_name, "db_status": "connected"}
