from fastapi import APIRouter, status, Depends, Request, Form
from pydantic import EmailStr
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.utils.exceptions import *
from app.models.user import Users
from app.schemas.user import *
from app.core.security import *
from app.services.auth import *
from app.utils.response import response
from fastapi import Request
from datetime import datetime, timezone

router = APIRouter(prefix="/auth", tags= ["Auth"])

@router.post("/register",summary="tạo tài khoảng" ,status_code=status.HTTP_201_CREATED)
def post_register(request: Request, email: EmailStr = Form(...), password: str = Form(...), full_name: str = Form(...), db: Session = Depends(get_db)):
    user = register(db, str(email), full_name, password)
    data = {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role
    }

    return response(
        status_code=201,
        message="Đăng ký tài khoản thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )
    
@router.post("/login", summary="đăng nhập tài khoảng" ,status_code=status.HTTP_200_OK)
def post_login(request: Request, email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):

    data = login(email,password,db)

    return response(
        status_code=200,
        message="Đăng nhập thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    ) 
