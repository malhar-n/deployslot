
from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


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
