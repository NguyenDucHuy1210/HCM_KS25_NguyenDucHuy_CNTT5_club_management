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

router = APIRouter(prefix="/auth")

@router.post("/register", status_code=status.HTTP_201_CREATED)
def post_register(email: EmailStr = Form(...), password: str = Form(...), full_name: str = Form(...), db: Session = Depends(get_db)):
    user = register(db, str(email), full_name, password)
    return {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role
    }
    
@router.post("/login", status_code=status.HTTP_200_OK)
def post_login(email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):

    return login(email, password, db)   
