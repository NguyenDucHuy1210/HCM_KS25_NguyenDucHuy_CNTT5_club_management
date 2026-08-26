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
router = APIRouter(prefix="/clubs")

@router.post("/", status_code=status.HTTP_201_CREATED)
def post_club(name : str = Form(...), description: str = Form(...), db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    club = create_clubs(name, description, db, current_user)
    data = {
        "name": club.name,
        "description": club.description,
        "created_at": club.created_at}

    return response(
        status_code=201,
        message="Tạo câu lạc bộ thành công!",
        data=data
    )


@router.get("/", status_code=status.HTTP_200_OK)
def get_clubs(name: str | None = None, db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    lists = print_clubs(db, current_user, name)
    
    if lists == []:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    data = [
        {
            "name": club.name,
            "description": club.description
        }for club in lists]

    return response(
        status_code=200,
        message="Lấy danh sách câu lạc bộ thành công!",
        data=data
    )


@router.get("/{id}", status_code=status.HTTP_200_OK)
def get_club_id(db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    lists = print_clubs_id(db, current_user)

    if lists == []:
        raise NotFoundException("Không tìm thấy câu lạc bộ!")

    data = [
        {
            "name": club.name,
            "description": club.description
        }for club in lists]

    return response(
        status_code=200,
        message="Lấy thông tin câu lạc bộ thành công!",
        data=data
    )


@router.put("/{club_id}",status_code=status.HTTP_200_OK)
def put_club(club_id: int, name: str = Form(...), description: str | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = put_club_id(club_id,name,description,db,current_user)

    return response(
        status_code=200,
        message="Cập nhật câu lạc bộ thành công!",
        data=data
    )



@router.patch("/{club_id}",status_code=status.HTTP_200_OK)
def patch_club(club_id: int, name: str = Form(...), description: str | None = Form(None),db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = patch_clubs_id(club_id,name,description,db,current_user)

    return response(
        status_code=200,
        message="Cập nhật câu lạc bộ thành công!",
        data=data
    )



@router.delete("/{club_id}",status_code=status.HTTP_200_OK)
def delete_club_api(club_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = delete_club(club_id,db,current_user)

    return response(
        status_code=200,
        message="Xóa câu lạc bộ thành công!",
        data=data
    )


@router.post("/{club_id}/members",status_code=status.HTTP_201_CREATED)
def add_club_member(club_id: int, user_id: int = Form(...), db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

    data = add_member(club_id,user_id,db,current_user)
    
    return response(
        status_code=201,
        message="Thêm thành viên thành công!",
        data=data
    )

@router.delete("/{id}/members/{user_id}",status_code=status.HTTP_200_OK)
def del_member_club(club_id: int, user_id: int, db: Session = Depends(get_db), current_user: Users = Depends(get_current_user)):

    data = delete_member(club_id, user_id, db, current_user)

    return response(
        status_code=200,
        message="Xóa thành viên thành công!",
        data=data
    )


@router.get("/{club_id}/members", status_code=status.HTTP_200_OK)
def get_club_members_api(club_id: int,db: Session = Depends(get_db),current_user: Users = Depends(get_current_user)):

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
        data=data
    )
