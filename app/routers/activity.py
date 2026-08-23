from fastapi import APIRouter, status, Depends
from app.db.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
router = APIRouter(prefix="/activity")