from enum import Enum

from app.enums.response_codes.base_response_code import BaseResponseCode


class HealthResponseCodes(BaseResponseCode):
    """
    defines response codes for the system-wide health
    """
    
    HEALTHY = "HEALTHY"
    DATABASE_CONNECTED = "DATABASE_CONNECTED"
    DATABASE_CONNECTION_FAILED = "DATABASE_CONNECTION_FAILED"