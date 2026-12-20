from app.data.vocabulary import vocabulary
from app.data.idioms import idioms


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_get_vocabulary(client):
    response = client.get("/vocabulary")

    assert response.status_code == 200
    assert response.json() == vocabulary


def test_get_idioms(client):
    response = client.get("/idioms")

    assert response.status_code == 200
    assert response.json() == idioms


def test_vocabulary_path_parameter(client):
    response = client.get("/vocabulary/reveal")

    assert response.status_code == 200
    assert response.json()["word"] == "reveal"
    assert response.json()["meaning"] == vocabulary["reveal"]


def test_vocabulary_case_insensitive(client):
    response = client.get("/vocabulary/REVEAL")

    assert response.status_code == 200
    assert response.json()["word"] == "reveal"


def test_vocabulary_not_found(client):
    response = client.get("/vocabulary/xyzabc")

    assert response.status_code == 404


def test_vocabulary_search(client):
    response = client.get(
        "/vocabulary",
        params={"search": "re"}
    )

    assert response.status_code == 200

    expected = {
        word: meaning
        for word, meaning in vocabulary.items()
        if "re" in word.lower()
    }

    assert response.json() == expected


def test_vocabulary_limit(client):
    response = client.get(
        "/vocabulary",
        params={"limit": 5}
    )

    assert response.status_code == 200
    assert len(response.json()) <= 5


def test_invalid_limit(client):
    response = client.get(
        "/vocabulary",
        params={"limit": -1}
    )

    assert response.status_code == 422


def test_idioms_limit(client):
    response = client.get(
        "/idioms",
        params={"limit": 3}
    )

    assert response.status_code == 200
    assert len(response.json()) <= 3