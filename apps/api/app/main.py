from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings
from .database import Base, engine
from .routers import auth, core

import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

settings = get_settings()
Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0")

frontend_url = os.getenv(
    "FRONTEND_URL",
    "http://localhost:3000",
).rstrip("/")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        frontend_url,
        "https://hr-volleyball-system.vercel.app",
        "http://localhost:3000",
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api")
app.include_router(core.router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok", "service": "volleyos-api"}
