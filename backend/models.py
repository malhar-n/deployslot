
from datetime import datetime
from sqlalchemy import (
    String,
    Text,
    DateTime,
    CheckConstraint,
    ForeignKey,
    Boolean,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
from sqlalchemy import Index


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


class Team(Base):

    __tablename__ = "teams"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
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

    members: Mapped[list["User"]] = relationship(
        back_populates="team"
    )



class User(Base):

    __tablename__ = "users"

    __table_args__ = (
        CheckConstraint(
            "role IN ('admin', 'developer', 'approver')",
            name="valid_user_role"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20),
        default="developer",
        nullable=False
    )

    team_id: Mapped[int | None] = mapped_column(
        ForeignKey("teams.id"),
        nullable=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    team: Mapped["Team | None"] = relationship(
        back_populates="members"
    )



class Reservation(Base):
    __tablename__ = "reservations"

    __table_args__ = (
        CheckConstraint(
            "end_time > start_time",
            name="valid_reservation_interval"
        ),
        CheckConstraint(
            "status IN ('Confirmed', 'Active', 'Completed', 'Cancelled')",
            name="valid_reservation_status"
        ),
        Index(
            "ix_reservation_environment_time",
            "environment_id",
            "start_time",
            "end_time"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    environment_id: Mapped[int] = mapped_column(
        ForeignKey("environments.id"),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    team_id: Mapped[int] = mapped_column(
        ForeignKey("teams.id"),
        nullable=False
    )

    start_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    end_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    purpose: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="Confirmed",
        server_default="Confirmed",
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    environment: Mapped["Environment"] = relationship()

    user: Mapped["User"] = relationship()

    team: Mapped["Team"] = relationship()
