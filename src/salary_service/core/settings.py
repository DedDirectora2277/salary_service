from pathlib import Path
from pydantic_settings import BaseSettings


BASE_DIR = Path(__file__).parent.parent.parent.parent


class Settings(BaseSettings):
    """Application settings."""

    # Database
    DATABASE_URL: str

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_PORT: int = 5432

    # JWT
    PRIVATE_KEY: str = (BASE_DIR / "private.pem").read_text()
    PUBLIC_KEY: str = (BASE_DIR / "public.pem").read_text()
    ALGORITHM: str = "RS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    # Application
    API_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Salary Service"
    DEBUG: bool = False

    class Config:
        env_file = ".env"


settings = Settings()
