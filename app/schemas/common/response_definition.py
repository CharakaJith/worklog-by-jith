from dataclasses import dataclass

from app.enums.response_codes.base_response_code import BaseResponseCode


@dataclass(frozen=True)
class ResponseDefinition:
    """
    defines the standard structure for reusable API response

    centralizes HTTP status codes, application-specific response codes and human-readable messages to ensure consistency across the API
    """

    status_code: int            # http statu code
    code: BaseResponseCode      # reponse code 
    message: str                # response message