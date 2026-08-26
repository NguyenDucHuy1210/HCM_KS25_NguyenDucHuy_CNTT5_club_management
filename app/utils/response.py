from typing import Any

from pydantic import BaseModel


class Response(BaseModel):
    status_code: int
    message: str
    data: Any = None
    error: str | None = None
    path: str | None = None
    timestamp: str | None = None


def response(
    status_code: int,
    message: str,
    data: Any = None,
    error: str | None = None,
    path: str | None = None,
    timestamp: str | None = None) -> dict[str, Any]:

    return Response(
        status_code=status_code,
        message=message,
        data=data,
        error=error,
        path=path,
        timestamp=timestamp).model_dump()