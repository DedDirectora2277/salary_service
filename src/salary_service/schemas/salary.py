from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime


class UserSalary(BaseModel):
    """Schema for user salary information."""
    username: str
    salary: Decimal
    next_raise_date: datetime | None = None

    class Config:
        from_attributes = True


class SalaryUpdate(BaseModel):
    salary: Decimal
    next_raise_date: datetime | None
