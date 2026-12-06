import pytest


@pytest.mark.parametrize("path", ["/", "/tasks", "/week", "/warnings"])
def test_pages_load(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert "Student Task Organizer" in response.text


def test_health_check(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
