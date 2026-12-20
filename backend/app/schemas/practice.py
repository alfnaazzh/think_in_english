from pydantic import BaseModel
from typing import Literal


class AnswerRequest(BaseModel):
    category: Literal["vocabulary", "idioms"]
    word: str
    answer: str


class AnswerResponse(BaseModel):
    word: str
    meaning: str
    user_answer: str
    correct: bool