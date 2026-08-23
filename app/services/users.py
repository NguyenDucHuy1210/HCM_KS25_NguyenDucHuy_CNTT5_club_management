from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.core.security import *
from app.models.user import Users
from app.schemas.user import UserCreate
from app.utils.exceptions import *
from fastapi import Depends
from app.models.user import enum_role
from app.dependencies.security import *

def get_current_admin(current_user: Users = Depends(get_current_user)):

    if current_user.role != enum_role.ADMIN:
        return None

    return current_user


def get_users(db: Session,name: str | None = None,email: str | None = None,status: bool | None = None):

    query = db.query(Users)

    if name:
        query = query.filter(Users.full_name.ilike(f"%{name}%"))

    if email:
        query = query.filter(Users.email.ilike(f"%{email}%"))

    if status is not None:
        query = query.filter(Users.is_active == status)

    return query.all()