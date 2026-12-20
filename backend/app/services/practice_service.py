import random
from uuid import uuid4
from threading import Lock

from app.data.vocabulary import vocabulary
from app.data.idioms import idioms

from app.schemas.practice import (
    QuestionRequest,
    QuestionResponse,
    AnswerRequest,
    AnswerResponse
)

from app.services.progress_service import (
    record_answer,
    get_mistakes
)


pending_questions = {}
sessions = {}
practice_lock = Lock()


def start_session():
    session_id = str(uuid4())

    with practice_lock:
        sessions[session_id] = False

    return {"session_id": session_id}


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
    with practice_lock:
        if data.session_id is not None:
            if data.session_id not in sessions:
                raise KeyError("Session not found")

        dataset = get_dataset(data.category)
        available_words = list(dataset.keys())

        if data.mistakes_only:
            mistakes = get_mistakes()

            available_words = [
                word for word in available_words
                if word in mistakes
            ]

        if not available_words:
            raise ValueError("No questions available")

        word = random.choice(available_words)
        meaning = dataset[word]

        question_id = str(uuid4())

        choices = []

        if data.mode == "multiple_choice":
            choices = generate_options(word, dataset)

        pending_questions[question_id] = (
            data.category,
            word,
            meaning,
            data.session_id
        )

        return QuestionResponse(
            question_id=question_id,
            category=data.category,
            mode=data.mode,
            definition=meaning,
            choices=choices
        )


def check_answer(data: AnswerRequest) -> AnswerResponse:
    with practice_lock:
        question = pending_questions.get(data.question_id)

        if question is None:
            raise KeyError("Question not found")

        category, word, meaning, session_id = question

        user_answer = data.answer.strip().lower()
        correct_answer = word.strip().lower()

        is_correct = user_answer == correct_answer

        new_session = (
            session_id is None
            or not sessions[session_id]
        )

        record_answer(
            word=word,
            meaning=meaning,
            correct=is_correct,
            new_session=new_session
        )

        if session_id is not None:
            sessions[session_id] = True

        pending_questions.pop(data.question_id)

        return AnswerResponse(
            category=category,
            word=word,
            meaning=meaning,
            user_answer=data.answer,
            correct=is_correct
        )