from fastapi import APIRouter, HTTPException

from app.schemas.practice import (
    QuestionRequest,
    QuestionResponse,
    AnswerRequest,
    AnswerResponse
)

from app.services.practice_service import (
    generate_question,
    check_answer
)


router = APIRouter(
    prefix="/practice",
    tags=["Practice"]
)


@router.post("/question", response_model=QuestionResponse)
def create_question(data: QuestionRequest):
    try:
        return generate_question(data)

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="No questions available"
        )


@router.post("/answer", response_model=AnswerResponse)
def submit_answer(data: AnswerRequest):
    try:
        return check_answer(data)

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Question not found or already answered"
        )