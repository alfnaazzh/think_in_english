from fastapi import APIRouter, HTTPException

from app.schemas.practice import (
    QuestionRequest,
    QuestionResponse,
    AnswerRequest,
    AnswerResponse
)

from app.services.practice_service import (
    start_session,
    generate_question,
    check_answer
)


router = APIRouter(
    prefix="/practice",
    tags=["Practice"]
)


@router.post("/session")
def create_session():
    return start_session()


@router.post("/question", response_model=QuestionResponse)
def create_question(data: QuestionRequest):
    try:
        return generate_question(data)

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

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