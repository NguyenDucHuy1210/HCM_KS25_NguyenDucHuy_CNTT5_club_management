from datetime import datetime

from sqlalchemy.orm import Session

from app.models.user import Users
from app.models.club import *
from app.models.activity import *

from app.utils.exceptions import *


def get_club_member(club_id: int,user_id: int,db: Session):
    member = (db.query(Club_Members).filter(Club_Members.club_id == club_id,Club_Members.user_id == user_id).first())

    return member


def check_club_member(club_id: int,user_id: int,db: Session):
    member = get_club_member(club_id,user_id,db)

    if member is None:
        raise ForbiddenException("Bạn không phải thành viên của câu lạc bộ!")

    return member


def create_activity(club_id: int,title: str,description: str | None,due_date: str | None,priority: enum_priority,assignee_id: int | None,db: Session,current_user: Users):
    club = (db.query(Clubs).filter(Clubs.id == club_id).first())

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    check_club_member(club_id,current_user.id,db)

    if assignee_id is not None:

        assignee = get_club_member(club_id,assignee_id,db)

        if assignee is None:
            raise BadRequestException("Assignee phải là thành viên của câu lạc bộ!")

    parsed_due_date = None

    if due_date is not None:

        try:
            parsed_due_date = datetime.fromisoformat(due_date)

        except ValueError:
            raise BadRequestException("due_date không đúng định dạng!"  )

    activity = Club_Activities(club_id=club_id,title=title,description=description,assignee_id=assignee_id,status=enum_status.TODO,priority=priority,due_date=parsed_due_date)

    db.add(activity)
    db.commit()
    db.refresh(activity)

    return activity

def get_activities(club_id: int,db: Session,current_user: Users,status_filter: enum_status | None = None,priority_filter: enum_priority | None = None,assignee_id: int | None = None,title: str | None = None,page: int = 1,size: int = 10,sort_by: str = "created_at",sort_order: str = "desc"):
    club = (db.query(Clubs).filter(Clubs.id == club_id).first())

    if club is None:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")


    check_club_member(club_id,current_user.id,db)

    query = (db.query(Club_Activities).filter(Club_Activities.club_id == club_id))

    if status_filter is not None:
        query = query.filter(Club_Activities.status == status_filter)

    if priority_filter is not None:
        query = query.filter(Club_Activities.priority == priority_filter)

    if assignee_id is not None:
        query = query.filter(Club_Activities.assignee_id == assignee_id)

    if title is not None:
        query = query.filter(Club_Activities.title.ilike(f"%{title}%"))

    total = query.count()

    if sort_by == "created_at":
        sort_column = Club_Activities.created_at

    elif sort_by == "due_date":
        sort_column = Club_Activities.due_date

    else:
        raise BadRequestException("sort_by chỉ được là created_at hoặc due_date!")

    if sort_order.lower() == "asc":

        query = query.order_by(sort_column.asc())

    elif sort_order.lower() == "desc":
        query = query.order_by(sort_column.desc())
    else:
        raise BadRequestException("sort_order chỉ được là asc hoặc desc!")

    offset = (page - 1) * size

    activities = query.offset(offset).limit(size).all()

    return {"total": total,"page": page,"size": size,"items": activities}


def get_activity_by_id(activity_id: int,db: Session,current_user: Users):

    activity = db.query(Club_Activities).filter(Club_Activities.id == activity_id).first()
    
    if activity is None:
        raise NotFoundException("Không tìm thấy hoạt động!")

    check_club_member(activity.club_id,current_user.id,db)
    return activity


def patch_activity_id(activity_id: int,title: str | None,description: str | None,due_date: str | None,priority: enum_priority | None,status: enum_status | None,assignee_id: int | None,db: Session,  current_user: Users):

    activity = db.query(Club_Activities).filter(Club_Activities.id == activity_id).first()

    if activity is None:
        raise NotFoundException("Không tìm thấy hoạt động!")

    member = check_club_member(activity.club_id,current_user.id,db)

    if member.role != enum_role.OWNER and activity.assignee_id != current_user.id:
        raise ForbiddenException("Bạn không có quyền cập nhật hoạt động này!")

    if title is not None:

        activity.title = title

    if description is not None:

        activity.description = description

    if due_date is not None:

        try:
            activity.due_date = datetime.fromisoformat(due_date)

        except ValueError:
            raise BadRequestException("due_date không đúng định dạng!")
    
    if priority is not None:

        activity.priority = priority

    if status is not None:

        activity.status = status

    if assignee_id is not None:

        assignee = get_club_member(activity.club_id,assignee_id,db)
        
        if assignee is None:
            raise BadRequestException("Assignee phải là thành viên của câu lạc bộ!")

        activity.assignee_id = assignee_id

    db.commit()
    db.refresh(activity)

    return activity


def delete_activity(activity_id: int, db: Session, current_user: Users):

    activity = db.query(Club_Activities).filter(Club_Activities.id == activity_id).first()

    if activity is None:
        raise NotFoundException("Không tìm thấy hoạt động!")

    member = check_club_member(activity.club_id,current_user.id,db)

    if member.role != enum_role.OWNER:

        raise ForbiddenException("Chỉ owner mới có quyền xóa hoạt động!")

    db.delete(activity)
    db.commit()

    return {"message": "Xóa hoạt động thành công!"}