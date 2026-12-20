from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    vocabulary,
    idioms,
    practice,
    progress
)


app = FastAPI(
    title="Think in English API",
    description="An English vocabulary and idiom learning application",
    version="1.0.0"
)


origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


app.include_router(vocabulary.router)
app.include_router(idioms.router)
app.include_router(practice.router)
app.include_router(progress.router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Think in English API"
    }