from fastapi import FastAPI

app = FastAPI(
    title="Incident Management API",
    description="A learning project for managing application incidents.",
    version="0.1.0",
)
 
@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "message": "Incident Management API is running"
        }
 
@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "incident-management-api",
    }