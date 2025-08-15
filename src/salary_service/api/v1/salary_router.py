from fastapi import APIRouter, Depends

from ...core.dependencies import (
    get_salary_service,
    get_current_user,
    get_current_admin
)
from ...db.models import User
from ...schemas.salary import UserSalary, SalaryUpdate
from ...services.salary_service import SalaryService


router = APIRouter(prefix="/salaries", tags=["Salaries"])


@router.get(
    "/me",
    response_model=UserSalary,
    summary="Get my salary information"
)
async def get_my_salary(
    current_user: User = Depends(get_current_user),
    salary_service: SalaryService = Depends(get_salary_service)
):
    """Get the salary information of the current user."""
    return await salary_service.get_my_salary(current_user)


@router.get(
    "",
    response_model=list[UserSalary],
    summary="Get all salaries (Admin only)"
)
async def get_all_salaries(
    current_user: User = Depends(get_current_admin),
    salary_service: SalaryService = Depends(get_salary_service)
):
    """Get a list of all users' salaries."""
    return await salary_service.get_all_salaries(current_user)

@router.put(
    "/{username}",
    response_model=UserSalary,
    summary="Update salary by username (Admin only)"
)
async def update_salary_by_username(
    username: str,
    salary_update: SalaryUpdate,
    current_user: User = Depends(get_current_admin),
    salary_service: SalaryService = Depends(get_salary_service)
):
    """Update the salary of a user by username."""
    return await salary_service.update_salary_by_username(
        username=username,
        salary_update=salary_update,
        current_user=current_user
    )
