from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_endpoint_password_question():
    response = client.post("/chat", json={"message": "I forgot my password"})

    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "knowledge_base"
    assert "reset your password" in body["answer"].lower()


def test_chat_endpoint_ticket_creation():
    response = client.post("/chat", json={"message": "Open ticket for printer issue"})

    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "tool"
    assert body["tool_used"] == "create_ticket"


def test_chat_endpoint_rejects_invalid_payload():
    response = client.post("/chat", json={"wrong_field": "test"})

    assert response.status_code == 422
