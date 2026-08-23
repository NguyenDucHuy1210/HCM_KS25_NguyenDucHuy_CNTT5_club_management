from app.db.database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
from enum import Enum as AsEnum
from datetime import datetime

class enum_role(str, AsEnum):
    USER = "USER"
    ADMIN = "ADMIN"

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, autoincrement=True, primary_key=True)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(50), nullable=False)
    role = Column(Enum(enum_role), default=enum_role.USER)
    is_active = Column(Boolean, default=True)
    created_at =Column(DateTime, nullable=False, default=datetime.utcnow)

    owned_clubs = relationship("Clubs",back_populates="owner")
    club_members = relationship("Club_Members",back_populates="user")
    assigned_activities = relationship("Club_Activities",back_populates="assignee")
    