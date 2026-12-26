from typing import Final

from fastapi import status

from app.schemas.common.response_definition import ResponseDefinition


class SystemResponses:
    INTERNAL_SERVER_ERROR: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        code="INTERNAL_SERVER_ERROR",
        message="An unexpected error occurred"
    )

    VALIDATION_ERROR: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        code="VALIDATION_ERROR",
        message="Validation failed"
    )