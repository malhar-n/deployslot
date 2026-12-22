
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from models import User, Team
from dependencies import require_roles

from schemas import (
    UserResponse,
    UserRoleUpdate,
    UserTeamUpdate,
    UserStatusUpdate
)


router = APIRouter(
    prefix="/users",
    tags=["User Management"],
    dependencies=[Depends(require_roles("admin"))]
)


# GET ALL USERS

@router.get("", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):

    return db.scalars(
        select(User).order_by(User.id)
    ).all()


# GET SINGLE USER

@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# UPDATE USER ROLE

@router.patch(
    "/{user_id}/role",
    response_model=UserResponse
)
def update_user_role(
    user_id: int,
    data: UserRoleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin"))
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.id == current_user.id:
        raise HTTPException(
            status_code=400,
            detail="Cannot modify your own role"
        )

    user.role = data.role

    db.commit()
    db.refresh(user)

    return user


# ASSIGN USER TO TEAM

@router.patch(
    "/{user_id}/team",
    response_model=UserResponse
)
def assign_team(
    user_id: int,
    data: UserTeamUpdate,
    db: Session = Depends(get_db)
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if data.team_id is not None:

        team = db.get(Team, data.team_id)

        if team is None:
            raise HTTPException(
                status_code=404,
                detail="Team not found"
            )

    user.team_id = data.team_id

    db.commit()
    db.refresh(user)

    return user


# ACTIVATE OR DEACTIVATE USER

@router.patch(
    "/{user_id}/status",
    response_model=UserResponse
)
def update_user_status(
    user_id: int,
    data: UserStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin"))
):

    user = db.get(User, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.id == current_user.id:
        raise HTTPException(
            status_code=400,
            detail="Cannot change your own account status"
        )

    user.is_active = data.is_active

    db.commit()
    db.refresh(user)

    return user
