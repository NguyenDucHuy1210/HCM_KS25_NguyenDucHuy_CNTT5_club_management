from datetime import datetime, timezone

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.db.database import Base, engine
from app.routers import auth, activity, club, users
from app.utils.exceptions import *
from app.utils.response import *

from app.models.user import Users
from app.models.club import Club_Members, Clubs
from app.models.activity import Club_Activities


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(activity.router)
app.include_router(club.router)
app.include_router(users.router)


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):

    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(
            status_code=exc.status_code,
            message=exc.message,
            error=exc.__class__.__name__,
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()
        )
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    return JSONResponse(
        status_code=422,
        content=error_response(
            status_code=422,
            message="Lỗi xác thực",
            error="RequestValidationError",
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()
        )
    )


@app.exception_handler(Exception)
async def generic_exception_handler(
    request: Request,
    exc: Exception
):

    return JSONResponse(
        status_code=500,
        content=error_response(
            status_code=500,
            message="Lỗi máy chủ nội bộ",
            error="InternalServerError",
            path=request.url.path,
            timestamp=datetime.now(timezone.utc).isoformat()
        )
    )


@app.get("/health-checking")
def get_health():

    return {
        "message": "API chạy thành công !"
    }