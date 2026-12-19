from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app= FastAPI()

class EnvironmentCreate(BaseModel):
    name: str
    status: Literal[
        "Available",
        "Maintenance",
        "Unavailable"
    ]

class EnvironmentStatusUpdate(BaseModel):
    status: Literal[
        "Available",
        "Maintenance",
        "Unavailable"
    ]

@app.get("/")

def home():
    return {
        "project":"Deployslot",
        "status":"Running"
    }


environments = [
    {
        "id": 1,
        "name": "QA",
        "status": "Available"
    },
    {
        "id": 2,
        "name": "Integration",
        "status": "Available"
    },
    {
        "id": 3,
        "name": "Staging",
        "status": "Maintenance"
    }
]

@app.get("/environments")
def get_environments():
    return environments

@app.get("/environments/{environment_id}")
def get_environment(environment_id: int):

    for environment in environments:
        if environment["id"] == environment_id:
            return environment

    raise HTTPException(
        status_code=404,
        detail="Environment not found"
    )

@app.post("/environments", status_code=201)
def create_environment(data: EnvironmentCreate):

    new_id = max(
        (env["id"] for env in environments),
        default=0
    ) + 1

    new_environment = {
        "id": new_id,
        "name": data.name,
        "status": data.status
    }

    environments.append(new_environment)

    return new_environment

@app.put("/environments/{environment_id}")
def update_environment(
    environment_id: int,
    data: EnvironmentCreate
):

    for environment in environments:

        if environment["id"] == environment_id:

            environment["name"] = data.name
            environment["status"] = data.status

            return environment

    raise HTTPException(
        status_code=404,
        detail="Environment not found"
    )

@app.patch("/environments/{environment_id}")
def update_status(
    environment_id: int,
    data: EnvironmentStatusUpdate
):

    for environment in environments:

        if environment["id"] == environment_id:

            environment["status"] = data.status

            return environment

    raise HTTPException(
        status_code=404,
        detail="Environment not found"
    )

@app.delete("/environments/{environment_id}")
def delete_environment(environment_id: int):

    for environment in environments:

        if environment["id"] == environment_id:

            environments.remove(environment)

            return {
                "message": "Environment deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Environment not found"
    )