from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.models.user import *
from app.core.security import decode_access_token
from app.db.database import get_db
from app.models.user import Users
from app.utils.exceptions import *

security = HTTPBearer(auto_error=False)


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security),db: Session = Depends(get_db)):

    if credentials is None:
        raise NotFoundException("Token không tồn tại!")

    token = credentials.credentials

    try:
        payload = decode_access_token(token)

    except ValueError as e:
        raise UnauthorizedException(str(e))


    user_id = payload.get("sub")

    if user_id is None:
        raise UnauthorizedException("Token không có sub")

    try:
        user_id = int(user_id)
        
    except (ValueError, TypeError):
        raise UnauthorizedException("sub trong token không hợp lệ")

    current_user = db.query(Users).filter(Users.id == user_id).first()

    if current_user is None:
        raise NotFoundException("User không tồn tại")

    return current_user

def get_current_admin(current_user: Users = Depends(get_current_user)):

    if current_user.role != enum_role.ADMIN:
        return None
    
    return current_user