from fastapi.testclient import TestClient


def test_get_all_users_as_admin(admin_client: TestClient):
    response = admin_client.get("/api/v1/users")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)
    
    admin_in_list = next(
        (user for user in data if user["username"] == "testadmin"),
        None
    )
    assert admin_in_list is not None
    assert admin_in_list["role"] == "admin"

def test_get_all_users_as_regular_user_fails(authenticated_client: TestClient):
    response = authenticated_client.get("/api/v1/users")
    assert response.status_code == 403

def test_get_all_users_as_anonymous_fails(client: TestClient):
    response = client.get("/api/v1/users")
    assert response.status_code == 401


def test_get_and_delete_user_by_id(admin_client: TestClient, client: TestClient):
    victim_username = "user_to_delete"
    victim_password = "password"
    register_response = client.post(
        "/api/v1/auth/register",
        json={"username": victim_username, "password": victim_password},
    )
    assert register_response.status_code == 201
    victim_id = register_response.json()["id"]

    get_response = admin_client.get(f"/api/v1/users/{victim_id}")
    assert get_response.status_code == 200
    assert get_response.json()["username"] == victim_username

    delete_response = admin_client.delete(f"/api/v1/users/{victim_id}")
    assert delete_response.status_code == 204 

    get_again_response = admin_client.get(f"/api/v1/users/{victim_id}")
    assert get_again_response.status_code == 404
