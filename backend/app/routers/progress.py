from fastapi import APIRouter

from app.services.progress_service import (
    get_progress,
    get_mistakes
)


router = APIRouter(
    prefix="/progress",
    tags=["Progress"]
)


@router.get("")
def view_progress():
    return get_progress()


@router.get("/mistakes")
def view_mistakes():
    return get_mistakes()