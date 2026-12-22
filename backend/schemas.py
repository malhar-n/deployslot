
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict
from pydantic import EmailStr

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