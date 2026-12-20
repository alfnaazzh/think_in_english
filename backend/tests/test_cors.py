def test_allowed_origin(client):
    response = client.get(
        "/vocabulary",
        headers={
            "Origin": "http://localhost:5173"
        }
    )

    assert response.status_code == 200

    assert response.headers[
        "access-control-allow-origin"
    ] == "http://localhost:5173"


def test_disallowed_origin(client):
    response = client.get(
        "/vocabulary",
        headers={
            "Origin": "http://example.com"
        }
    )

    assert "access-control-allow-origin" not in response.headers


def test_cors_preflight(client):
    response = client.options(
        "/practice/answer",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type"
        }
    )

    assert response.status_code == 200

    assert response.headers[
        "access-control-allow-origin"
    ] == "http://localhost:5173"

    assert "POST" in response.headers[
        "access-control-allow-methods"
    ]