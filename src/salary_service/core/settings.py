from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # Database
    DATABASE_URL: str

    # JWT
    PRIVATE_KEY: str
    PUBLIC_KEY: str
    ALGORITHM: str = "RS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    # Application
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Salary Service"
    DEBUG: bool = False

    class Config:
        env_file = ".env"


settings = Settings()
