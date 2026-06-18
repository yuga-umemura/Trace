from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_stores():
    response = client.get("/stores")
    assert response.status_code == 200

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    first = data[0]
    assert "id" in first
    assert "name" in first
    assert "tagline" in first


def test_get_store_detail():
    response = client.get("/stores/journal-standard")
    assert response.status_code == 200

    data = response.json()
    assert data["slug"] == "journal-standard"
    assert data["name"] == "JOURNAL STANDARD"
    assert "description" in data
    assert "priceRange" in data


def tet_get_store_not_found():
    response = client.get("/stores/non-existent-store")
    assert response.status_code == 404
