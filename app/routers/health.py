from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.database.database import get_db

# health check router path
# group endpoints under Health in swagger
router = APIRouter(
    prefix="/health",
    tags=["Health"]
)


@router.get("")
def health_check():
    """
    check if the API is running and responsive

    returns the application health status without checking external dependencies
    """

    return {
        "status": "healthy"
    }

@router.get("/db")
def database_health_check(db: Session = Depends(get_db)):
    """
    verify PostgreSQL database connectivity

    uses an injected database session to execute a lightweight query and confirm that the database is accessible

    raises:
        HTTPException: returns HTTP 503 if the database check fails
    """

    try:
        # execute a lightweight query without accessing any db tables
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:
        # return generic error without exposing internal database errors
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )

