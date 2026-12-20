from fastapi import FastAPI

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


app.include_router(vocabulary.router)
app.include_router(idioms.router)
app.include_router(practice.router)
app.include_router(progress.router)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Think in English API"
    }