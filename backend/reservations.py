
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from datetime import datetime, timezone

from database import get_db
from models import Reservation, Environment, User
from dependencies import require_roles
from schemas import ReservationCreate, ReservationResponse

router = APIRouter(
    prefix="/reservations",
    tags=["Reservations"]
)


@router.post(
    "",
    response_model=ReservationResponse,
    status_code=201
)
def create_reservation(
    data: ReservationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin", "developer")
    )
):
    # 1. Check team membership
    if current_user.team_id is None:
        raise HTTPException(
            status_code=400,
            detail="You must belong to a team"
        )

    # 2. Check environment existence
    environment = db.scalar(
        select(Environment)
        .where(Environment.id == data.environment_id)
        .with_for_update()
    )

    if environment is None:
        raise HTTPException(
            status_code=404,
            detail="Environment not found"
        )

    # 3. Check environment availability
    if environment.status != "Available":
        raise HTTPException(
            status_code=409,
            detail="Environment is not available"
        )

    # Recheck time after acquiring the database lock
    if data.start_time < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=400,
            detail="Start time cannot be in the past"
        )

    # 4. Detect overlapping reservations
    conflict = db.scalar(
        select(Reservation)
        .where(
            Reservation.environment_id == data.environment_id,
            Reservation.status.in_(["Confirmed", "Active"]),
            Reservation.start_time < data.end_time,
            Reservation.end_time > data.start_time
        )
        .limit(1)
    )

    if conflict is not None:
        raise HTTPException(
            status_code=409,
            detail="Reservation overlaps an existing booking"
        )

    # 5. Create reservation
    reservation = Reservation(
        environment_id=data.environment_id,
        user_id=current_user.id,
        team_id=current_user.team_id,
        start_time=data.start_time,
        end_time=data.end_time,
        purpose=data.purpose,
        status="Confirmed"
    )

    db.add(reservation)
    db.commit()
    db.refresh(reservation)

    return reservation
