from typing import Final

from fastapi import status

from app.enums.response_codes.system_response_codes import SystemResponseCodes
from app.schemas.common.response_definition import ResponseDefinition


class SystemResponses:
    """
    centralized response definitions for application-wide errors and global exception handling
    """

    # returned when an unexpected or unhandled exception occurs
    # hide internal exception details from client
    INTERNAL_SERVER_ERROR: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        code=SystemResponseCodes.INTERNAL_SERVER_ERROR,
        message="An unexpected error occurred"
    )

    # returned when incoming request data fails validation
    VALIDATION_ERROR: Final[ResponseDefinition] = ResponseDefinition(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        code=SystemResponseCodes.VALIDATION_ERROR,
        message="Validation failed"
    )