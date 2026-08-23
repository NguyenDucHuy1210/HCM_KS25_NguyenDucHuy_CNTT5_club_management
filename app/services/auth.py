from sqlalchemy.orm import Session

from app.core.security import *
from app.models.user import Users
from app.schemas.user import UserCreate
from app.utils.exceptions import *


def register(db: Session, payload: UserCreate) -> Users:
    check_email = db.query(Users).filter(Users.email == payload.email).first()

    if check_email is not None:
        raise BadRequestException("Email đã tồn tại!")

    user = Users(
        email=payload.email,
        full_name=payload.full_name,
        password_hash=hash_password(payload.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def login(email: str, password: str, db: Session):
    user = db.query(Users).filter(Users.email == email).first()

    if user is None:
        raise UnauthorizedException("Email hoặc mật khẩu không đúng!")

    if not verify_password(password,user.password_hash):
        raise UnauthorizedException("Email hoặc mật khẩu không đúng!")

    if not user.is_active:
        raise ForbiddenException("Tài khoản không hoạt động!")

    access_token = create_access_token(
        data={
            "sub": str(user.id),
            "email": user.email,
            "role": user.role.value
        }
    )

    return {"access_token": access_token,}
