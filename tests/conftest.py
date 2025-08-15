import pytest
from typing import AsyncGenerator, Generator
import pytest_asyncio
from sqlalchemy import update, text
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from fastapi.testclient import TestClient

from src.salary_service.db.models import Base, User, UserRole
from src.salary_service.db.session import get_session
from src.salary_service.main import app


TEST_DATABASE_URL = "sqlite+aiosqlite:///file:memdb1?mode=memory&cache=shared"
test_engine = create_async_engine(
    TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = async_sessionmaker(
    autocommit=False, autoflush=False, bind=test_engine
)


async def override_get_session() -> AsyncGenerator[AsyncSession, None]:
    async with TestingSessionLocal() as session:
        yield session


app.dependency_overrides[get_session] = override_get_session


@pytest_asyncio.fixture(scope="session", autouse=True)
async def setup_database():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture(scope="function")
def client() -> Generator[TestClient, None, None]:
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(scope="function")
def authenticated_client(client: TestClient):

    client.post(
        "/api/v1/auth/register",
        json={"username": "testuser", "password": "testpassword"},
    )

    login_response = client.post(
        "/api/v1/auth/token",
        data={"username": "testuser", "password": "testpassword"},
    )
    token = login_response.json().get("access_token")

    client.headers.update({"Authorization": f"Bearer {token}"})
    yield client


@pytest.fixture(scope="function")
def admin_client(client: TestClient) -> Generator[TestClient, None, None]:
    username = "testadmin"
    password = "testpassword"
    client.post(
        "/api/v1/auth/register",
        json={"username": username, "password": password},
    )


    from .conftest import TestingSessionLocal
    
    async def upgrade_user_role():
        async with TestingSessionLocal() as session:
            await session.execute(
                update(User)
                .where(User.username == username)
                .values(role=UserRole.ADMIN)
            )
            await session.commit()
            
    import asyncio
    asyncio.run(upgrade_user_role())

    login_response = client.post(
        "/api/v1/auth/token",
        data={"username": username, "password": password},
    )
    token = login_response.json().get("access_token")
    client.headers.update({"Authorization": f"Bearer {token}"})
    
    yield client


@pytest.fixture(scope="function", autouse=True)
def clean_database(client: TestClient):
    yield
    
    from .conftest import TestingSessionLocal

    async def cleanup():
        async with TestingSessionLocal() as session:
            async with session.begin():
                await session.execute(text("DELETE FROM users;"))
            await session.commit()

    import asyncio
    asyncio.run(cleanup())
