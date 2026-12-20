from app.data.vocabulary import vocabulary


def create_question(
    client,
    mode="typing",
    session_id=None,
    mistakes_only=False
):
    response = client.post(
        "/practice/question",
        json={
            "category": "vocabulary",
            "mode": mode,
            "session_id": session_id,
            "mistakes_only": mistakes_only
        }
    )

    assert response.status_code == 200

    return response.json()


def find_answer(question):
    for word, meaning in vocabulary.items():
        if meaning == question["definition"]:
            return word

    raise AssertionError("Answer not found")


def submit_answer(client, question_id, answer):
    return client.post(
        "/practice/answer",
        json={
            "question_id": question_id,
            "answer": answer
        }
    )


def test_typing_question(client):
    question = create_question(client)

    assert "question_id" in question
    assert "definition" in question
    assert question["choices"] == []


def test_multiple_choice_question(client):
    question = create_question(
        client,
        mode="multiple_choice"
    )

    assert len(question["choices"]) == min(4, len(vocabulary))

    assert any(
        vocabulary[word] == question["definition"]
        for word in question["choices"]
    )


def test_correct_answer(client, monkeypatch):
    monkeypatch.setattr(
        "app.services.practice_service.random.choice",
        lambda words: words[0]
    )

    question = create_question(client)
    answer = find_answer(question)

    response = submit_answer(
        client,
        question["question_id"],
        answer
    )

    assert response.status_code == 200
    assert response.json()["correct"] is True


def test_incorrect_answer(client):
    question = create_question(client)

    response = submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    assert response.status_code == 200
    assert response.json()["correct"] is False


def test_question_cannot_be_answered_twice(client):
    question = create_question(client)

    submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    response = submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    assert response.status_code == 404


def test_progress_after_answer(client):
    question = create_question(client)

    submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    response = client.get("/progress")
    progress = response.json()

    assert progress["total_questions"] == 1
    assert progress["incorrect_answers"] == 1
    assert progress["correct_answers"] == 0
    assert progress["accuracy"] == 0


def test_mistakes_added(client):
    question = create_question(client)

    response = submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    word = response.json()["word"]

    mistakes = client.get("/progress/mistakes").json()

    assert word in mistakes


def test_mistakes_removed_after_correct_answer(client):
    question = create_question(client)

    response = submit_answer(
        client,
        question["question_id"],
        "xyzabc"
    )

    word = response.json()["word"]

    mistake_question = create_question(
        client,
        mistakes_only=True
    )

    response = submit_answer(
        client,
        mistake_question["question_id"],
        word
    )

    assert response.status_code == 200
    assert response.json()["correct"] is True

    mistakes = client.get("/progress/mistakes").json()
    progress = client.get("/progress").json()

    assert word not in mistakes
    assert progress["incorrect_answers"] == 1
    assert progress["correct_answers"] == 1
    assert progress["mistakes_remaining"] == 0
    assert progress["accuracy"] == 50.0


def test_session_tracking(client):
    response = client.post("/practice/session")

    assert response.status_code == 200

    session_id = response.json()["session_id"]

    for _ in range(3):
        question = create_question(
            client,
            session_id=session_id
        )

        submit_answer(
            client,
            question["question_id"],
            "xyzabc"
        )

    progress = client.get("/progress").json()

    assert progress["sessions"] == 1
    assert progress["total_questions"] == 3


def test_invalid_category(client):
    response = client.post(
        "/practice/question",
        json={
            "category": "grammar",
            "mode": "typing"
        }
    )

    assert response.status_code == 422