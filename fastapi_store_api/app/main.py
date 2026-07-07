from __future__ import annotations

from fastapi import FastAPI

from .auth import require_jwt
from .database import init_db
from .routers import create_auth_router, create_model_router


app = FastAPI(
    title="Mock Store API",
    description="A SQLite-backed FastAPI training API with open and JWT-secured versions.",
    version="1.0.0",
)


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/", tags=["health"])
def root() -> dict:
    return {
        "message": "Mock Store API",
        "open_version": "/api/v1",
        "secured_version": "/api/v2",
        "docs": "/docs",
    }


@app.get("/health", tags=["health"])
def health() -> dict:
    return {"status": "ok"}


app.include_router(create_model_router(), prefix="/api/v1")
app.include_router(create_auth_router(), prefix="/api/v2")
app.include_router(create_model_router(require_jwt), prefix="/api/v2")
