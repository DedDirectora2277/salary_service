from fastapi import APIRouter, Depends, status

from ...core.dependencies import get_current_admin, get_user_service
from ...db.models import User
from ...schemas.user import UserRead, UserUpdate
from ...services.user_service import UserService


router = APIRouter(prefix="/users", tags=["Users"])


@router.get(
    "",
    response_model=list[UserRead],
    summary="Get all users (Admin only)",
)
async def get_all_users(
    current_admin: User = Depends(get_current_admin),
    user_service: UserService = Depends(get_user_service)
):
    """Get a list of all users."""
    return await user_service.get_all_users(current_admin)


@router.get(
    "/{user_id}",
    response_model=UserRead,
    summary="Get user by ID (Admin only)"
)
async def get_user_by_id(
    user_id: int,
    current_admin: User = Depends(get_current_admin),
    user_service: UserService = Depends(get_user_service)
):
    """Get a user by ID."""
    user_model = await user_service.get_user_by_id(user_id)
    return UserRead.model_validate(user_model, from_attributes=True)


@router.get(
    "/username/{username}",
    response_model=UserRead,
    summary="Get user by username (Admin only)"
)
async def get_user_by_username(
    username: str,
    current_admin: User = Depends(get_current_admin),
    user_service: UserService = Depends(get_user_service)
):
    """Get a user by username."""
    user_model = await user_service.get_user_by_username(username)
    return UserRead.model_validate(user_model, from_attributes=True)


@router.put(
    "/{user_id}",
    response_model=UserRead,
    summary="Update user information (Admin only)"
)
async def update_user(
    user_id: int,
    user_update: UserUpdate,
    current_admin: User = Depends(get_current_admin),
    user_service: UserService = Depends(get_user_service)
):
    """Update user information."""
    return await user_service.update_user(
        user_id,
        user_update,
        current_admin
    )


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a user (Admin only)"
)
async def delete_user(
    user_id: int,
    current_admin: User = Depends(get_current_admin),
    user_service: UserService = Depends(get_user_service)
):
    """Delete a user by ID."""
    await user_service.delete_user(user_id, current_admin)
