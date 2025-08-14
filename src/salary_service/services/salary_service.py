from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .user_service import UserService

from ..db.models import User
from ..schemas.salary import UserSalary, SalaryUpdate


class SalaryService:
    def __init__(
            self,
            session: AsyncSession,
            user_service: UserService,
        ):
        self.session = session
        self.user_service = user_service

    async def get_my_salary(self, current_user: User) -> UserSalary:
        """Get the salary information of the current user."""
        return UserSalary(
            username=current_user.username,
            salary=current_user.salary,
            next_raise_date=current_user.next_raise_date
        )

    async def get_all_salaries(
            self,
            current_user: User
        ) -> list[UserSalary]:

        self.user_service.ensure_admin(
            current_user,
            "Only admins can view all salaries"
        )

        result = await self.session.execute(
            select(
                User.username,
                User.salary,
                User.next_raise_date
            )
        )

        rows = result.all()
        return [
            UserSalary(
                username=row.username,
                salary=row.salary,
                next_raise_date=row.next_raise_date
            )
            for row in rows
        ]

    async def update_salary_by_username(
            self,
            username: str,
            salary_update: SalaryUpdate,
            current_user: User
        ) -> UserSalary:
        """Update the salary of a user by username."""

        self.user_service.ensure_admin(
            current_user,
            "Only admins can update user salaries"
        )

        user = await self.user_service.get_user_by_username(username)

        user.salary = salary_update.salary
        user.next_raise_date = salary_update.next_raise_date

        await self.session.commit()
        await self.session.refresh(user)

        return UserSalary(
            username=user.username,
            salary=user.salary,
            next_raise_date=user.next_raise_date
        )
