from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from ..db.models import User, UserRole
from ..schemas.user import UserRead, UserUpdate


class UserService:
    def __init__(self, session: AsyncSession):
        self.session = session

    def ensure_admin(
            self,
            current_user: User,
            detail: str = "Only admins can perform this action"
        ) -> None:
        """Ensure the current user is an admin."""
        if current_user.role != UserRole.ADMIN:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=detail
            )

    async def get_user_by_id(self, user_id: int) -> User:
        """Get user by ID."""
        result = await self.session.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user

    async def get_user_by_username(self, username: str) -> User:
        """Get user by username."""
        result = await self.session.execute(
            select(User).where(User.username == username)
        )
        user = result.scalar_one_or_none()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user

    async def update_user(
            self,
            user_id: int,
            user_update: UserUpdate,
            current_user: User
        ) -> UserRead:
        """Update user information."""

        self._ensure_admin(
            current_user,
            "Only admins can update user information"
        )

        user = await self._get_user_by_id(user_id)

        update_data = user_update.model_dump(exclude_unset=True)

        if "username" in update_data:
            user.username = update_data["username"]
        if "role" in update_data:
            user.role = update_data["role"]
        if "salary" in update_data:
            user.salary = update_data["salary"] or Decimal("0.00")
        if "next_raise_date" in update_data:
            user.next_raise_date = update_data["next_raise_date"]

        await self.session.commit()
        await self.session.refresh(user)

        return UserRead.model_validate(user, from_attributes=True)

    async def delete_user(self, user_id: int, current_user: User) -> None:
        """Delete a user by ID."""
        self._ensure_admin(
            current_user,
            "Only admins can delete users"
        )

        user = await self._get_user_by_id(user_id)
        await self.session.delete(user)
        await self.session.commit()

    async def get_all_users(self, current_user: User) -> list[UserRead]:
        """Get all users."""
        self._ensure_admin(
            current_user,
            "Only admins can view all users"
        )

        result = await self.session.execute(
            select(User)
        )
        users = result.scalars().all()
        return [
            UserRead.model_validate(user, from_attributes=True)
            for user in users
        ]
