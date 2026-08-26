from sqlalchemy.orm import Session
from app.core.security import *
from app.models.user import Users
from app.utils.exceptions import *
from app.dependencies.security import *
from app.schemas.club import *
from app.models.club import *
from app.models.activity import *

def create_clubs(name: str, description: str, db: Session, current_user: Users):

    check_club = db.query(Clubs).filter(Clubs.name == name).first()

    if check_club is not None:
        raise BadRequestException("Tên club đã tồn tại!")

    club = Clubs(
        name=name,
        description=description,
        owner_id=current_user.id)

    db.add(club)
    db.flush()

    member = Club_Members(
        club_id=club.id,
        user_id=current_user.id,
        role=enum_role.OWNER)


    db.add(member)
    db.commit()
    db.refresh(club)

    return club

def print_clubs(db: Session, current_user: Users, name: str | None = None):
    query = db.query(Clubs).join(Club_Members,Club_Members.club_id == Clubs.id).filter(Club_Members.user_id == current_user.id, Club_Members.role.in_([enum_role.OWNER,enum_role.MEMBER]))

    if name:
        query = query.filter(Clubs.name.ilike(f"%{name}%"))
    
    return query.all()


def print_clubs_id(club_id: int, db: Session, current_user: Users):
    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    member = (db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == current_user.id).first())

    if member is None:
        raise ForbiddenException("Bạn không phải thành viên của câu lạc bộ!")

    return club

def put_club_id(club_id: int,name: str,description: str,db: Session, current_user: Users):

    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    if club.owner_id != current_user.id:
        raise ForbiddenException("Chỉ OWNER mới được sửa câu lạc bộ!")

    club.name = name
    club.description = description

    db.commit()
    db.refresh(club)

    return club

def patch_clubs_id(club_id: int,name: str | None,description: str | None,db: Session,current_user: Users):

    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    if club.owner_id != current_user.id:
        raise ForbiddenException("Chỉ OWNER mới được sửa câu lạc bộ!")

    if name is not None:
        club.name = name

    if description is not None:
        club.description = description

    db.commit()
    db.refresh(club)

    return club


def delete_club(club_id: int, db: Session, current_user: Users):

    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    owner = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == current_user.id,Club_Members.role == enum_role.OWNER).first()

    if owner is None:
        raise ForbiddenException("Chỉ OWNER mới được xóa câu lạc bộ!")

    db.query(Club_Activities).filter(Club_Activities.club_id == club_id).delete(synchronize_session=False)

    db.query(Club_Members).filter(Club_Members.club_id == club_id).delete(synchronize_session=False)

    db.delete(club)
    db.commit()

    return {"message": "Xóa câu lạc bộ thành công!"}


def add_member(club_id: int, user_id: int, db: Session, current_user: Users):
    
    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    owner = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == current_user.id,Club_Members.role == enum_role.OWNER).first()

    if owner is None:
        raise ForbiddenException("Chỉ OWNER mới được thêm thành viên!")

    user = db.query(Users).filter(Users.id == user_id).first()

    if user is None:
        raise NotFoundException("Không tìm thấy người dùng!")

    existing_member = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == user_id).first()

    if existing_member is not None:
        raise BadRequestException("Người dùng đã là thành viên của câu lạc bộ!")

    member = Club_Members(
        club_id=club_id,
        user_id=user_id,
        role=enum_role.MEMBER)

    db.add(member)
    db.commit()
    db.refresh(member)

    return {
        "club_id": member.club_id,
        "user_id": member.user_id,
        "role": member.role}

def delete_member(club_id: int,user_id: int,db: Session,current_user: Users):

    club = db.query(Clubs).filter(Clubs.id == club_id ).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    owner = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == current_user.id,Club_Members.role == enum_role.OWNER).first()

    if owner is None:
        raise ForbiddenException("Chỉ OWNER mới được xóa thành viên!")

    member = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == user_id).first()

    if member is None:
        raise NotFoundException("Người dùng không phải thành viên của câu lạc bộ!")

    if member.role == enum_role.OWNER:
        raise ForbiddenException("Không được xóa OWNER của câu lạc bộ!")

    db.delete(member)
    db.commit()

    return {"message": "Xóa thành viên thành công!"}

def get_club_members(club_id: int,db: Session,current_user: Users):
    
    club = db.query(Clubs).filter(Clubs.id == club_id).first()

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")
    
    current_member = db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == current_user.id).first()

    if current_member is None:
        raise ForbiddenException("Bạn không phải thành viên của câu lạc bộ!")

    members = db.query(Club_Members).filter(Club_Members.club_id == club_id).all()

    return members

    