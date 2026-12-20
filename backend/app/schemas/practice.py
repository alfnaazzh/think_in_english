from pydantic import BaseModel
from typing import Literal

Category = Literal["vocabulary", "idioms"]
Mode = Literal["typing", "multiple_choice"]


class QuestionRequest(BaseModel):
    category: Category
    mode: Mode
    session_id: str | None = None
    mistakes_only: bool = False


class QuestionResponse(BaseModel):
    question_id: str
    category: Category
    mode: Mode
    definition: str
    choices: list[str]


class AnswerRequest(BaseModel):
    question_id: str
    answer: str


class AnswerResponse(BaseModel):
    category: Category
    word: str
    meaning: str
    user_answer: str
    correct: bool