from fastapi import APIRouter, status, Depends,HTTPException
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.user import *
from app.routers.auth import *
from app.dependencies.security import *
from app.services.users import *
from app.utils.response import response
from fastapi import Request
from datetime import datetime, timezone
router = APIRouter(prefix="/users",tags=["Users"])


@router.get("/me",summary="trả thông tin người dùng hiện tại", status_code=status.HTTP_200_OK)
def get_me(request: Request, current_user: Users = Depends(get_current_user)):

    data = {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "role": current_user.role}

    return response(
        status_code=200,
        message="Lấy thông tin tài khoản thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )

@router.get("/",summary="trả thông tin người dùng hiện tại chỉ admin",status_code=status.HTTP_200_OK)
def get_all_users(request: Request, name: str | None = None,email: str | None = None,status: bool | None = None,db: Session = Depends(get_db), current_admin: Users = Depends(get_current_admin)):

    if current_admin is None:
        raise ForbiddenException("Chỉ Admin mới truy cập được chức năng!")

    lists = get_users(db, name, email, status)

    if lists == []:

        raise NotFoundException("Không tìm thấy tài khoản!")

    data = [
        {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role
        }for user in lists]

    return response(
        status_code=200,
        message="Lấy danh sách tài khoản thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )
    