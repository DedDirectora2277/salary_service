from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from ...core.dependencies import get_auth_service
from ...schemas.user import UserCreate, UserRead, Token
from ...services.auth_service import AuthService


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)
async def register_user(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service)
):
    """Register a new user."""
    return await auth_service.create_user(user_data)


@router.post(
    "/token",
    response_model=Token,
    summary="Get an access token"
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    auth_service: AuthService = Depends(get_auth_service)
):
    """Authenticate a user and return a JWT token."""
    return await auth_service.authenticate_user(
        username=form_data.username,
        password=form_data.password
    )
