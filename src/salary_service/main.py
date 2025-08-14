from fastapi import FastAPI

from .api.router import main_api_router
from .core.settings import settings


app = FastAPI(
    title=settings.PROJECT_NAME,
    debug=settings.DEBUG,
    version="1.0.0",
    description="Salary Service API",
)


app.include_router(main_api_router, prefix=settings.API_PREFIX)


@app.get("/", tags=["Root"])
async def read_root():
    return {
        "message": f"Welcome to the {settings.PROJECT_NAME} API",
        "docs_url": "/docs",
        "redoc_url": "/redoc",
    }
