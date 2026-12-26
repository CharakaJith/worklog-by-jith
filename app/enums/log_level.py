from enum import Enum


class LogLevel(str, Enum):
    """
    defines supported application logging severity levels
    """

    DEBUG = "DEBUG"             # diagnostic information used during development
    INFO = "INFO"               # general operational information
    WARNING = "WARNING"         # potential issue - keep application running and operation continuing
    ERROR = "ERROR"             # error - keep the application running, but prevents an operation
    CRITICAL = "CRITICAL"       # severe failure - prevents application from running