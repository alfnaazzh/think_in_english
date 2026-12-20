import random
from uuid import uuid4

from app.data.vocabulary import vocabulary
from app.data.idioms import idioms
from app.schemas.practice import (
    Category,
    QuestionRequest,
    QuestionResponse,
    AnswerRequest,
    AnswerResponse
)


pending_questions: dict[str, tuple[Category, str, str]] = {}


def get_dataset(category):
    if category == "vocabulary":
        return vocabulary

    return idioms


def generate_options(answer, dataset):
    words = list(dataset.keys())
    words.remove(answer)

    choices = random.sample(words, min(3, len(words)))
    choices.append(answer)
    random.shuffle(choices)

    return choices


def generate_question(data: QuestionRequest) -> QuestionResponse:
    dataset = get_dataset(data.category)

    if not dataset:
        raise ValueError("No questions available")

    word = random.choice(list(dataset.keys()))
    meaning = dataset[word]

    question_id = str(uuid4())

    choices = []

    if data.mode == "multiple_choice":
        choices = generate_options(word, dataset)

    pending_questions[question_id] = (
        data.category,
        word,
        meaning
    )

    return QuestionResponse(
        question_id=question_id,
        category=data.category,
        mode=data.mode,
        definition=meaning,
        choices=choices
    )


def check_answer(data: AnswerRequest) -> AnswerResponse:
    question = pending_questions.pop(data.question_id, None)

    if question is None:
        raise KeyError("Question not found")

    category, word, meaning = question

    user_answer = data.answer.strip().lower()
    correct_answer = word.strip().lower()

    return AnswerResponse(
        category=category,
        word=word,
        meaning=meaning,
        user_answer=data.answer,
        correct=user_answer == correct_answer
    )