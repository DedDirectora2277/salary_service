from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ..db.models import User
from ..db.session import get_session
from ..services.user_service import UserService
from .security import get_current_user_id, oauth2_scheme


def get_user_service(
        session: AsyncSession = Depends(get_session)
) -> UserService:
    return UserService(session)


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        user_service: UserService = Depends(get_user_service),
) -> User:
    user_id = get_current_user_id(token)
    user = await user_service.get_user_by_id(user_id)
    return user
