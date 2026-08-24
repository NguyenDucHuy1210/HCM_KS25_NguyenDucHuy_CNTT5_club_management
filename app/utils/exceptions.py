from typing import Any


class AppException(Exception):
    status_code: int = 500
    message: str = "Lỗi máy chủ nội bộ"
    data: Any = None
    error: str | None = None
    path: str | None = None
    timestamp: str | None = None

    def __init__(
        self,
        message: str = None,
        data: Any = None,
        error: str = None,
        path: str = None,
        timestamp: str = None
    ):
        self.message = message or self.message
        self.data = data
        self.error = error
        self.path = path
        self.timestamp = timestamp

        super().__init__(self.message)


class BadRequestException(AppException):
    status_code = 400
    message = "Yêu cầu không hợp lệ"


class UnauthorizedException(AppException):
    status_code = 401
    message = "Chưa xác thực dữ liệu"


class ForbiddenException(AppException):
    status_code = 403
    message = "Ngoại lệ Bị từ chối"


class NotFoundException(AppException):
    status_code = 404
    message = "Không tìm thấy tài nguyên"

    