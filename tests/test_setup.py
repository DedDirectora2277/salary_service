from fastapi.testclient import TestClient


def test_client_fixture_works(client: TestClient):
    assert isinstance(client, TestClient)
    print("\n✅ Фикстура 'client' успешно создана, conftest.py работает!")


def test_authenticated_client_fixture_works(authenticated_client: TestClient):
    assert "Authorization" in authenticated_client.headers
    assert authenticated_client.headers["Authorization"].startswith("Bearer ")
    print("\n✅ Фикстура 'authenticated_client' успешно создана, система аутентификации в тестах работает!")
