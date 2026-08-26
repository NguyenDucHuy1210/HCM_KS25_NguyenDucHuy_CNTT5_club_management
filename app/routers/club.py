from fastapi import APIRouter, status, Depends, Form
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.user import *
from app.models.club import *
from app.schemas.club import *
from app.routers.auth import *
from app.dependencies.security import *
from app.services.club import *
from app.utils.response import response
from fastapi import Request
from datetime import datetime, timezone
router = APIRouter(prefix="/clubs", tags= ["Clubs"])

@router.post("/",summary="user đăng nhập tạo câu lạc bộ", status_code=status.HTTP_201_CREATED)
def post_club(request: Request, name : str = Form(...), description: str = Form(...), db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    club = create_clubs(name, description, db, current_user)
    data = {
        "name": club.name,
        "description": club.description,
        "created_at": club.created_at}

    return response(
        status_code=201,
        message="Tạo câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.get("/",summary=" chỉ trả câu lạc bộ mà user là owner/member", status_code=status.HTTP_200_OK)
def get_clubs(request: Request, name: str | None = None, db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    lists = print_clubs(db, current_user, name)
    
    if lists == []:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    data = [
        {
            "id": club.id,
            "name": club.name,
            "description": club.description
        }for club in lists]

    return response(
        status_code=200,
        message="Lấy danh sách câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.get("/{id}",summary=" chỉ thành viên câu lạc bộ mới được xem.", status_code=status.HTTP_200_OK)
def get_club_id(request: Request,club_id: int, db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    club  = print_clubs_id(club_id, db, current_user)

    if club  == []:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    data = {   
            "id": club.id,
            "name": club.name,
            "description": club.description}
        

    return response(
        status_code=200,
        message="Lấy thông tin câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.put("/{club_id}",summary="chỉnh sửa câu lạc bộ",status_code=status.HTTP_200_OK)
def put_club(request: Request, club_id: int, name: str = Form(...), description: str | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = put_club_id(club_id,name,description,db,current_user)

    return response(
        status_code=200,
        message="Cập nhật câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )



@router.patch("/{club_id}",summary="chỉnh sửa câu lạc bộ",status_code=status.HTTP_200_OK)
def patch_club(request: Request, club_id: int, name: str = Form(...), description: str | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = patch_clubs_id(club_id,name,description,db,current_user)

    return response(
        status_code=200,
        message="Cập nhật câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )



@router.delete("/{club_id}",summary="xóa câu lạc bộ",status_code=status.HTTP_200_OK)
def delete_club_api(request: Request, club_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = delete_club(club_id,db,current_user)

    return response(
        status_code=200,
        message="Xóa câu lạc bộ thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.post("/{club_id}/members",summary="owner thêm user vào câu lạc bộ",status_code=status.HTTP_201_CREATED)
def add_club_member(request: Request, club_id: int, user_id: int = Form(...), db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = add_member(club_id,user_id,db,current_user)
    
    return response(
        status_code=201,
        message="Thêm thành viên thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )

@router.delete("/{id}/members/{user_id}",summary="owner xóa member",status_code=status.HTTP_200_OK)
def del_member_club(request: Request, club_id: int, user_id: int, db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    data = delete_member(club_id, user_id, db, current_user)

    return response(
        status_code=200,
        message="Xóa thành viên thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@router.get("/{club_id}/members",summary="trả danh sách member và role trong câu lạc bộ.", status_code=status.HTTP_200_OK)
def get_club_members_api(request: Request, club_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    members = get_club_members(club_id, db, current_user)

    if members == []:
        raise NotFoundException("Câu lạc bộ chưa có thành viên!")

    data = [
        {
            "user_id": member.user_id,
            "role": member.role}
        for member in members]

    return response(
        status_code=200,
        message="Lấy danh sách thành viên thành công!",
        data=data,
        path=request.url.path,
        timestamp=datetime.now(timezone.utc).isoformat()
    )
