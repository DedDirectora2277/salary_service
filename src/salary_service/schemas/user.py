from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime

from ..db.models import UserRole


class UserCreate(BaseModel):
    """Schema for user creation."""
    username: str
    password: str
    role: UserRole = UserRole.EMPLOYEE
    salary: Decimal | None = Decimal("0.00")
    next_raise_date: datetime | None = None


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserRead(BaseModel):
    """Schema for reading user data."""
    id: int
    username: str
    role: UserRole

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    username: str
    role: UserRole = UserRole.EMPLOYEE
    salary: Decimal | None = Decimal("0.00")
    next_raise_date: datetime | None = None
