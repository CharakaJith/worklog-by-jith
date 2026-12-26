from typing import Final

from fastapi import status

from app.schemas.common.response_definition import ResponseDefinition


class HealthResponses:
    HEALTHY: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_200_OK,
        code="HEALTHY",
        message="Application is healthy"
    )

    DATABASE_CONNECTED: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_200_OK,
        code="DATABASE_CONNECTED",
        message="Database connection successful"
    )

    DATABASE_CONNECTION_FAILED: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        code="DATABASE_CONNECTION_FAILED",
        message="Database connection failed"
    )