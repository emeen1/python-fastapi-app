from fastapi.testclient import TestClient

from app.main import app


def test_root_message():
    client = TestClient(app)
    res = client.get("/")
    assert res.status_code == 200
    assert res.json() == {"message": "the server is now active"}


def test_health_ok():
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"ok": True}



from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402

client_root = TestClient(app)


def test_root_message():
    response = client_root.get("/")
    assert response.json() == {"message": "Bonjour de Imane Nouam - version 2"}