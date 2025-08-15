from fastapi.testclient import TestClient


def test_get_my_salary_authenticated(authenticated_client: TestClient):
    response = authenticated_client.get("/api/v1/salaries/me")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"


def test_get_all_salaries_as_admin(admin_client: TestClient):
    response = admin_client.get("/api/v1/salaries")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_all_salaries_as_regular_user_fails(authenticated_client: TestClient):
    response = authenticated_client.get("/api/v1/salaries")
    assert response.status_code == 403


def test_get_all_salaries_as_anonymous_fails(client: TestClient):
    response = client.get("/api/v1/salaries")
    assert response.status_code == 401
