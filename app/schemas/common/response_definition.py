from dataclasses import dataclass


@dataclass(frozen=True)
class ResponseDefinition:
    """
    defines the standard structure for reusable API response

    centralizes HTTP status codes, application-specific response codes and human-readable messages to ensure consistency across the API
    """

    status_code: int    # http statu code
    code: str           # reponse code 
    message: str        # response message