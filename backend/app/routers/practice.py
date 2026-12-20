from fastapi import APIRouter, HTTPException
from app.schemas.practice import AnswerRequest, AnswerResponse
from app.services.practice_service import check_answer

router = APIRouter(
    prefix="/practice",
    tags=["Practice"]
)


@router.post("/answer", response_model=AnswerResponse)
def submit_answer(data: AnswerRequest):
    try:
        return check_answer(data)

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Word or idiom not found"
        )