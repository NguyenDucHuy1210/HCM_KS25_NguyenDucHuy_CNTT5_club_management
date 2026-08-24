from sqlalchemy.orm import Session
from app.core.security import *
from app.models.user import Users
from app.utils.exceptions import *
from app.dependencies.security import *



def get_users(db: Session,name: str | None = None,email: str | None = None,status: bool | None = None):

    query = db.query(Users)

    if name:
        query = query.filter(Users.full_name.ilike(f"%{name}%"))

    if email:
        query = query.filter(Users.email.ilike(f"%{email}%"))

    if status is not None:
        query = query.filter(Users.is_active == status)

    return query.all()