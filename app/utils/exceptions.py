class AppException(Exception):
    status_code: int = 500
    message: str = "Lỗi máy chủ nội bộ"

    def __init__(self, message: str = None):
        self.message = message or self.message
        super().__init__(self.message)


class BadRequestException(AppException):
    status_code = 400
    message = "Yêu cầu không hợp lệ"


class ForbiddenException(AppException):
    status_code = 403
    message = "Ngoại lệ Bị từ chối"


class UnauthorizedException(AppException):
    status_code = 401
    message = "Chưa xác thực dữ liệu"


class NotFoundException(AppException):
    status_code = 404
    message = "Không tìm thấy tài nguyên"
