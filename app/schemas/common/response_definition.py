from dataclasses import dataclass


@dataclass(frozen=True)
class ResponseDefinition:
    status_code: int
    code: str
    message: str