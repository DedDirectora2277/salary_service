from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from decimal import Decimal

from ..db.models import User, UserRole
from ..core.security import (
    verify_password,
    create_access_token,
    get_password_hash
)
from ..schemas.user import UserCreate, UserRead, Token


class AuthService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_user(self, user_create: UserCreate) -> UserRead:
        """Create a new user."""

        result = await self.session.execute(
            select(User).where(User.username == user_create.username)
        )
        if result.scalar_one_or_none():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username already exists"
            )

        hashed_password = get_password_hash(user_create.password)
        user = User(
            username=user_create.username,
            hashed_password=hashed_password,
            role=UserRole.EMPLOYEE,
            salary=user_create.salary or Decimal("0.00"),
            next_raise_date=user_create.next_raise_date
        )
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return UserRead.model_validate(user, from_attributes=True)

    async def authenticate_user(
            self,
            username: str,
            password: str
        ) -> Token:
        """Authenticate a user and return a JWT token."""
        result = await self.session.execute(
            select(User).where(User.username == username)
        )
        user: User | None = result.scalar_one_or_none()
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password",
                headers={"WWW-Authenticate": "Bearer"}
            )
        token = create_access_token(str(user.id))
        return Token(access_token=token, token_type="bearer")
