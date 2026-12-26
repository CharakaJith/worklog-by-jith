from enum import Enum


class HealthResponseCodes(str, Enum):
    """
    defines response codes for the system-wide health
    """
    
    HEALTHY = "HEALTHY"
    DATABASE_CONNECTED = "DATABASE_CONNECTED"
    DATABASE_CONNECTION_FAILED = "DATABASE_CONNECTION_FAILED"