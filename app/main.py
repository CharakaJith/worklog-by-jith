"""
application entry point for the Worklog by Jith API

initialises the FastAPI application, configures API metadata and registers application routers
"""

from fastapi import FastAPI

from app.routers import health

# initialise the FastAPI application with metadata
# used by Swagger and OpenAPI doc
app = FastAPI(
    title="Worklog by Jith",
    description="Personal career and engineering worklog API",
    version="1.0.0"
)

# register application routers
app.include_router(health.router)