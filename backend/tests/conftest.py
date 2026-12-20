import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.utils import storage
from app.services import practice_service


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(
        storage,
        "PROGRESS_FILE",
        tmp_path / "progress.json"
    )

    monkeypatch.setattr(
        practice_service,
        "pending_questions",
        {}
    )

    monkeypatch.setattr(
        practice_service,
        "sessions",
        {}
    )

    with TestClient(app) as test_client:
        yield test_client