from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, status

app = FastAPI(
    title="Incident Management API",
    description="A learning project for managing application incidents.",
    version="0.1.0",
)

incidents = [
    {
        "id": 101,
        "title": "Production application unavailable",
        "application": "Manufacturing Execution System",
        "priority": "critical",
        "status": "open",
    },

    {
        "id": 102,
        "title": "Users cannot generate reports",
        "application": "Reporting Portal",
        "priority": "high",
        "status": "in_progress",
    },
    {
        "id": 103,
        "title": "Incorrect material status displayed",
        "application": "Inventory Management System",
        "priority": "medium",
        "status": "resolved",
    },
]

@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Incident Management API is running"}

@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "incident-management-api",
    }

@app.get(
    "/incidents/{incident_id}",
    summary="Get an incident",
    description="Return one incident using its unique positive identifier.",
)

def get_incident(
    incident_id: Annotated[
        int,
        Path(
            gt=0,
            description="Unique positive identifier of the incident",
        ),],) -> dict:

    for incident in incidents:
        if incident["id"] == incident_id:
            return incident
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Incident not found",
    )