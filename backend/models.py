
from datetime import datetime
from sqlalchemy import (
    String, Text, DateTime, CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Environment(Base):

    __tablename__ = "environments"

    __table_args__ = (
        CheckConstraint(
            "status IN ('Available', 'Maintenance', 'Unavailable')",
            name="valid_environment_status"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Available"
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
