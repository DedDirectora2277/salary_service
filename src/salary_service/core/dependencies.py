from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.models import User, UserRole
from ..db.session import get_session
from ..services.user_service import UserService
from ..services.auth_service import AuthService
from ..services.salary_service import SalaryService
from .security import get_current_user_id, oauth2_scheme


def get_user_service(
        session: AsyncSession = Depends(get_session)
) -> UserService:
    return UserService(session)


def get_auth_service(
        session: AsyncSession = Depends(get_session),
) -> AuthService:
    return AuthService(session)


def get_salary_service(
        session: AsyncSession = Depends(get_session),
        user_service: UserService = Depends(get_user_service)
) -> SalaryService:
    return SalaryService(session, user_service)


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        user_service: UserService = Depends(get_user_service),
) -> User:
    user_id = await get_current_user_id(token)
    user = await user_service.get_user_by_id(user_id)
    return user


async def get_current_admin(
        current_user: User = Depends(get_current_user),
) -> User:
    """Ensure the current user is an admin."""
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can perform this action"
        )
    return current_user
