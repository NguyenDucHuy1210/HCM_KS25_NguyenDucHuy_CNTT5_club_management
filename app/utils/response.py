from typing import Any
from pydantic import BaseModel


class ErrorResponse(BaseModel):
    status_code: int
    message: str
    data: Any = None


def error_response(status_code: int, message: str, data: Any = None) -> dict[str, Any]:
    return ErrorResponse(status_code=status_code, message=message, data=data).model_dump()
    