from datetime import datetime
from decimal import Decimal
from enum import Enum

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Enum as SQL_Enum,
    Numeric
)
from sqlalchemy.orm import DeclarativeBase


class UserRole(str, Enum):
    """User roles enumeration."""
    ADMIN = "admin"
    EMPLOYEE = "employee"


class Base(DeclarativeBase):
    """Base class for all models."""
    pass


class User(Base):
    """User model for storing employee information."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(
        SQL_Enum(UserRole),
        default=UserRole.EMPLOYEE,
        nullable=False
    )
    salary = Column(
        Numeric(precision=10, scale=2),
        nullable=False,
        default=Decimal("0.00")
    )
    next_raise_date = Column(
        DateTime(timezone=True),
        nullable=True
    )
