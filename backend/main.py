from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from auth import router as auth_router
from database import get_db
from models import Environment
from schemas import (
    EnvironmentCreate,
    EnvironmentStatusUpdate,
    EnvironmentResponse
)


app = FastAPI(title="DeploySlot API")
app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "project": "DeploySlot",
        "status": "Running"
    }

@app.get(
    "/environments",
    response_model=list[EnvironmentResponse]
)
def get_environments(db: Session = Depends(get_db)):

    statement = select(Environment).order_by(Environment.id)

    environments = db.scalars(statement).all()

    return environments

@app.get(
    "/environments/{environment_id}",
    response_model=EnvironmentResponse
)
def get_environment(
    environment_id: int,
    db: Session = Depends(get_db)
):

    environment = db.get(Environment, environment_id)

    if environment is None:
        raise HTTPException(
            status_code=404,
            detail="Environment not found"
        )

    return environment

@app.post(
    "/environments",
    status_code=201,
    response_model=EnvironmentResponse
)
def create_environment(
    data: EnvironmentCreate,
    db: Session = Depends(get_db)
):

    environment = Environment(
        name=data.name,
        status=data.status,
        description=data.description
    )

    db.add(environment)

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Environment name already exists"
        )

    db.refresh(environment)

    return environment

@app.put(
    "/environments/{environment_id}",
    response_model=EnvironmentResponse
)
def update_environment(
    environment_id: int,
    data: EnvironmentCreate,
    db: Session = Depends(get_db)
):

    environment = db.get(Environment, environment_id)

    if environment is None:
        raise HTTPException(
            status_code=404,
            detail="Environment not found"
        )

    environment.name = data.name
    environment.status = data.status
    environment.description = data.description

    try:
        db.commit()

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Environment name already exists"
        )

    db.refresh(environment)

    return environment

@app.patch(
    "/environments/{environment_id}",
    response_model=EnvironmentResponse
)
def update_status(
    environment_id: int,
    data: EnvironmentStatusUpdate,
    db: Session = Depends(get_db)
):

    environment = db.get(Environment, environment_id)

    if environment is None:
        raise HTTPException(
            status_code=404,
            detail="Environment not found"
        )

    environment.status = data.status

    db.commit()
    db.refresh(environment)

    return environment

@app.delete("/environments/{environment_id}")
def delete_environment(
    environment_id: int,
    db: Session = Depends(get_db)
):

    environment = db.get(Environment, environment_id)

    if environment is None:
        raise HTTPException(
            status_code=404,
            detail="Environment not found"
        )

    db.delete(environment)
    db.commit()

    return {
        "message": "Environment deleted successfully"
    }