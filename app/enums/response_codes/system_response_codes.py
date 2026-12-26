from enum import Enum


class SystemResponseCodes(str, Enum):
    """
    defines response codes for the system
    """

    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"