
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import Team
from dependencies import require_roles
from schemas import TeamCreate, TeamResponse


router = APIRouter(
    prefix="/teams",
    tags=["Team Management"],
    dependencies=[Depends(require_roles("admin"))]
)


# GET ALL TEAMS

@router.get("", response_model=list[TeamResponse])
def get_teams(db: Session = Depends(get_db)):

    return db.scalars(
        select(Team).order_by(Team.id)
    ).all()


# GET SINGLE TEAM

@router.get("/{team_id}", response_model=TeamResponse)
def get_team(
    team_id: int,
    db: Session = Depends(get_db)
):

    team = db.get(Team, team_id)

    if team is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found"
        )

    return team


# CREATE TEAM

@router.post(
    "",
    response_model=TeamResponse,
    status_code=201
)
def create_team(
    data: TeamCreate,
    db: Session = Depends(get_db)
):

    team = Team(
        name=data.name,
        description=data.description
    )

    db.add(team)

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Team name already exists"
        )

    db.refresh(team)

    return team
