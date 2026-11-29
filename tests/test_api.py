from fastapi.testclient import TestClient

from main import app, redis_client

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["redis"] == "healthy"


def test_get_wishlists_reads_postgres():
    redis_client.delete("all_wishlists")

    response = client.get("/wishlists")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
