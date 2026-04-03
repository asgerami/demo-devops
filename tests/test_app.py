import pytest

from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_home_json(client):
    r = client.get("/")
    assert r.status_code == 200
    data = r.get_json()
    assert data["service"] == "demo-devops"
    assert "CI/CD" in data["topics"]


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"
