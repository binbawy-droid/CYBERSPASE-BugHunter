from fastapi.testclient import TestClient

from integrations.chatgpt_action import server

client = TestClient(server.app)


def test_health_is_public():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_skills_requires_bearer_token(monkeypatch):
    monkeypatch.setattr(server, "APP_TOKEN", "test-token")
    assert client.get("/skills").status_code == 401
    response = client.get("/skills", headers={"Authorization": "Bearer test-token"})
    assert response.status_code == 200
    assert response.json()["count"] >= 0


def test_scope_check_is_default_deny_and_deny_wins(monkeypatch):
    monkeypatch.setattr(server, "APP_TOKEN", "test-token")
    headers = {"Authorization": "Bearer test-token"}
    response = client.post("/scope/check", headers=headers, json={
        "in_scope": ["example.com"],
        "out_of_scope": ["admin.example.com"],
        "targets": ["https://www.example.com", "https://admin.example.com", "https://outside.test"],
    })
    assert response.status_code == 200
    results = response.json()["results"]
    assert [item["in_scope"] for item in results] == [True, False, False]


def test_unconfigured_token_fails_closed(monkeypatch):
    monkeypatch.setattr(server, "APP_TOKEN", "")
    response = client.get("/skills", headers={"Authorization": "Bearer anything"})
    assert response.status_code == 503


def test_scope_check_rejects_blank_rules(monkeypatch):
    monkeypatch.setattr(server, "APP_TOKEN", "test-token")
    response = client.post(
        "/scope/check",
        headers={"Authorization": "Bearer test-token"},
        json={"in_scope": ["   "], "targets": ["example.com"]},
    )
    assert response.status_code == 422


def test_scope_check_rejects_oversized_target(monkeypatch):
    monkeypatch.setattr(server, "APP_TOKEN", "test-token")
    response = client.post(
        "/scope/check",
        headers={"Authorization": "Bearer test-token"},
        json={"in_scope": ["example.com"], "targets": ["a" * 2049]},
    )
    assert response.status_code == 422
