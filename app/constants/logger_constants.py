from typing import Final

# application logger name
LOGGER_NAME: Final[str] = "app"

# log storage configs
DEFAULT_LOG_DIRECTORY: Final[str] = "logs"
DEFAULT_LOG_RETENTION_DAYS: Final[int] = 30

# log file names
APPLICATION_LOG_FILE: Final[str] = "application.log"
ERROR_LOG_FILE: Final[str] = "error.log"

# log formatting configs
LOG_DATE_FORMAT: Final[str] = "%Y-%m-%d %H:%M:%S"
LOG_FORMAT: Final[str] = (
    "%(asctime)s UTC | %(levelname)-8s | %(name)s | %(message)s"
)

# log rotation configs
LOG_ROTATION_TIME: Final[str] = "midnight"
LOG_ROTATION_INTERVAL: Final[int] = 1
LOG_ENCODING: Final[str] = "utf-8"