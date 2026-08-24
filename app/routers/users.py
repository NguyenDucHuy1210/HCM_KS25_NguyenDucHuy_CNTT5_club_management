from fastapi import APIRouter, status, Depends
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.user import *
from app.routers.auth import *
from app.dependencies.security import *
from app.services.users import *

router = APIRouter(prefix="/users")


@router.get("/me",status_code=status.HTTP_200_OK)
def get_me(current_user: Users = Depends(get_current_user)):

    return {
        "id": current_user.id,
        "email": current_user.email,
        "full_name": current_user.full_name,
        "role": current_user.role
    }

@router.get("/")
def get_all_users(name: str | None = None,email: str | None = None,status: bool | None = None,db: Session = Depends(get_db), current_admin: Users = Depends(get_current_admin)):

    if current_admin is None:

        raise ForbiddenException("Chỉ Admin mới truy cập được chức năng!")

    lists = get_users(db, name, email, status)

    if lists == []:

        raise NotFoundException("Không tìm thấy tài khoản!")

    return [
        {
            "id": user.id,
            "email": user.email,
            "full_name": user.full_name,
            "role": user.role
        }
        for user in lists
    ]
    