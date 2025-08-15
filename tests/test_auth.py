from fastapi.testclient import TestClient


def test_register_user_success(client: TestClient):
    response = client.post(
        "/api/v1/auth/register",
        json={"username": "newuser", "password": "newpassword"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "newuser"
    assert data["role"] == "employee"


def test_register_existing_user_fails(client: TestClient):
    client.post(
        "/api/v1/auth/register",
        json={"username": "existinguser", "password": "password"},
    )
    response = client.post(
        "/api/v1/auth/register",
        json={"username": "existinguser", "password": "password"},
    )
    assert response.status_code == 409


def test_login_success(client: TestClient):
    client.post(
        "/api/v1/auth/register",
        json={"username": "loginuser", "password": "loginpassword"},
    )
    response = client.post(
        "/api/v1/auth/token",
        data={"username": "loginuser", "password": "loginpassword"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password_fails(client: TestClient):
    client.post(
        "/api/v1/auth/register",
        json={"username": "wrongpassuser", "password": "correctpassword"},
    )
    response = client.post(
        "/api/v1/auth/token",
        data={"username": "wrongpassuser", "password": "WRONGpassword"},
    )
    assert response.status_code == 401
