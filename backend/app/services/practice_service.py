from app.data.vocabulary import vocabulary
from app.data.idioms import idioms
from app.schemas.practice import AnswerRequest, AnswerResponse


def check_answer(data: AnswerRequest) -> AnswerResponse:
    dataset = vocabulary if data.category == "vocabulary" else idioms

    word = data.word.strip().lower()
    user_answer = data.answer.strip().lower()

    for key, meaning in dataset.items():
        if key.lower() == word:
            return AnswerResponse(
                word=key,
                meaning=meaning,
                user_answer=data.answer,
                correct=user_answer == key.lower()
            )

    raise KeyError("Word or idiom not found")