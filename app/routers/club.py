from fastapi import APIRouter, status, Depends
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.user import *
from app.routers.auth import *
from app.dependencies.security import *

router = APIRouter(prefix="/clubs")



    


