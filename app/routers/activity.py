from fastapi import APIRouter, status, Depends, Form
from sqlalchemy.orm import Session
from app.utils.exceptions import *
from app.db.database import get_db
from app.models.user import Users
from app.models.activity import enum_priority, enum_status
from app.utils.response import response
from app.dependencies.security import get_current_user
from app.services.activity import *
from fastapi import Request
from datetime import datetime, timezone

router = APIRouter(prefix="/activity", tags= ["Activity"])

@router.post("/clubs/{club_id}/activities",summary="thành viên có quyền tạo hoạt động câu lạc bộ với title, description, due_date, priority.",status_code=status.HTTP_201_CREATED)
def post_activities(request: Request, club_id: int,title: str = Form(...),description: str | None = Form(None),due_date: str | None = Form(None),priority: enum_priority = Form(...),assignee_id: int | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = create_activity(club_id,title,description,due_date,priority,assignee_id,db,current_user)

    return response(
        status_code=201,
        message="Tạo hoạt động thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )

@router.get("/clubs/{club_id}/activities",summary="trả hoạt động câu lạc bộ thuộc câu lạc bộ",status_code=status.HTTP_200_OK)
def get_club_activities(request: Request, club_id: int,status_filter: enum_status | None = None,priority_filter: enum_priority | None = None,assignee_id: int | None = None,title: str | None = None,page: int = 1,size: int = 10,sort_by: str = "created_at",sort_order: str = "desc",db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    if page < 1:
        raise BadRequestException("page phải lớn hơn hoặc bằng 1!")
    
    if size < 1 or size > 100:
        raise BadRequestException("size phải từ 1 đến 100!")

    data = get_activities(club_id=club_id,db=db,current_user=current_user,status_filter=status_filter,priority_filter=priority_filter,assignee_id=assignee_id,title=title,page=page,size=size,sort_by=sort_by,sort_order=sort_order)

    return response(
        status_code=200,
        message="Lấy danh sách hoạt động thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
        )

@router.get("/activities/{activity_id}",summary="kiểm tra user thuộc câu lạc bộ trước khi trả dữ liệu.",status_code=status.HTTP_200_OK)
def get_activity(request: Request, activity_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = get_activity_by_id(activity_id,db,current_user)

    return response(
        status_code=200,
        message="Lấy thông tin hoạt động thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.patch("/activities/{activity_id}",summary="cập nhật các trường hợp lệ",status_code=status.HTTP_200_OK)
def patch_activity(request: Request, activity_id: int,title: str | None = Form(None),description: str | None = Form(None),due_date: str | None = Form(None),priority: enum_priority | None = Form(None),status: enum_status | None = Form(None),assignee_id: int | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = patch_activity_id(activity_id,title,description,due_date,priority,status,assignee_id,db,current_user)

    return response(
        status_code=200,
        message="Cập nhật hoạt động thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )

@router.delete("/activities/{activity_id}",summary="Xóa hoạt động câu lạc bộ",status_code=status.HTTP_204_NO_CONTENT)
def delete_activity_api(activity_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = delete_activity(activity_id,db,current_user)
