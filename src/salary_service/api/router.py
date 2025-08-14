from fastapi import APIRouter

from .v1 import auth_router, user_router, salary_router


api_v1_router = APIRouter()
api_v1_router.include_router(auth_router.router)
api_v1_router.include_router(user_router.router)
api_v1_router.include_router(salary_router.router)


main_api_router = APIRouter()
main_api_router.include_router(api_v1_router, prefix="/v1")
