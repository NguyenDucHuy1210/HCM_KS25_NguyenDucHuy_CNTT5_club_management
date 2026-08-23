from fastapi import APIRouter, status, Depends, Request, Form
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
def post_register(email: str = Form(...), password: str = Form(...), full_name: str = Form(...), db: Session = Depends(get_db)):
    payload = UserCreate(
        email=email,
        full_name=full_name,
        password=password
    )

    return register(db, payload)
    
@router.post("/login", status_code=status.HTTP_200_OK)
def post_login(email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):

    return login(email, password, db)   

    
