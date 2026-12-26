from typing import Final

from fastapi import status

from app.enums.response_codes.health_response_codes import HealthResponseCodes
from app.schemas.common.response_definition import ResponseDefinition


class HealthResponses:
    """
    centralized response definitions for application and db health checks
    """

    # returned when the application is running and responding successfully
    HEALTHY: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_200_OK,
        code=HealthResponseCodes.HEALTHY,
        message="Application is healthy"
    )

    # returned when the db connection is successfully verified
    DATABASE_CONNECTED: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_200_OK,
        code=HealthResponseCodes.DATABASE_CONNECTED,
        message="Database connection successful"
    )

    # returned when the database connection cannot be established or verified
    DATABASE_CONNECTION_FAILED: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        code=HealthResponseCodes.DATABASE_CONNECTION_FAILED,
        message="Database connection failed"
    )