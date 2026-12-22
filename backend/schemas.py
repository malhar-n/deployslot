
from datetime import datetime,timezone
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict
from pydantic import EmailStr
from pydantic import AwareDatetime, model_validator
EnvironmentStatus = Literal[
    "Available",
    "Maintenance",
    "Unavailable"
]


class EnvironmentCreate(BaseModel):

    name: str = Field(min_length=1, max_length=100)
    status: EnvironmentStatus = "Available"
    description: str | None = None


class EnvironmentStatusUpdate(BaseModel):

    status: EnvironmentStatus


class EnvironmentResponse(BaseModel):

    id: int
    name: str
    status: EnvironmentStatus
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)



class UserRegister(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )


class UserResponse(BaseModel):

    id: int
    full_name: str
    email: EmailStr
    role: str
    team_id: int | None
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


class TokenResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"

# USER MANAGEMENT SCHEMAS

class UserRoleUpdate(BaseModel):
    role: Literal["admin", "developer", "approver"]


class UserTeamUpdate(BaseModel):
    team_id: int | None = None


class UserStatusUpdate(BaseModel):
    is_active: bool


# TEAM MANAGEMENT SCHEMAS

class TeamCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = None


class TeamResponse(BaseModel):
    id: int
    name: str
    description: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ReservationCreate(BaseModel):
    environment_id: int = Field(gt=0)
    start_time: AwareDatetime
    end_time: AwareDatetime
    purpose: str = Field(min_length=5, max_length=500)

    @model_validator(mode="after")
    def validate_time_interval(self):
        if self.end_time <= self.start_time:
            raise ValueError(
                "End time must be after start time"
            )

        if self.start_time < datetime.now(timezone.utc):
            raise ValueError(
                "Start time cannot be in the past"
            )

        return self


class ReservationResponse(BaseModel):
    id: int
    environment_id: int
    user_id: int
    team_id: int
    start_time: datetime
    end_time: datetime
    purpose: str
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
