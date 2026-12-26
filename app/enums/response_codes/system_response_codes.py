from enum import Enum

from app.enums.response_codes.base_response_code import BaseResponseCode


class SystemResponseCodes(BaseResponseCode):
    """
    defines response codes for the system
    """

    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"