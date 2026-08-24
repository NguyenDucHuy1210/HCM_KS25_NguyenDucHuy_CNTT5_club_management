from typing import Any

from pydantic import BaseModel


class ErrorResponse(BaseModel):
    status_code: int
    message: str
    data: Any = None
    error: str | None = None
    path: str | None = None
    timestamp: str | None = None


def error_response(
    status_code: int,
    message: str,
    data: Any = None,
    error: str | None = None,
    path: str | None = None,
    timestamp: str | None = None) -> dict[str, Any]:

    return ErrorResponse(
        status_code=status_code,
        message=message,
        data=data,
        error=error,
        path=path,
        timestamp=timestamp).model_dump()