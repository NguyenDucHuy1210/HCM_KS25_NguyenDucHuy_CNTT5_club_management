from app.db.database import Base
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from enum import Enum as AsEnum
from datetime import datetime

class enum_role(str, AsEnum):
    OWNER = "OWNER"
    MEMBER = "MEMBER"

class Clubs(Base):
    __tablename__ ="clubs"
    id = Column(Integer, autoincrement=True, primary_key=True)
    name = Column(String(100), nullable=False)
    description =Column(Text, nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id"),nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    owner = relationship("Users",back_populates="owned_clubs")
    members = relationship("Club_Members",back_populates="club")
    activities = relationship("Club_Activities",back_populates="club")

class Club_Members(Base):
    __tablename__ = "club_members"
    club_id = Column(Integer,ForeignKey("clubs.id"),primary_key=True)
    user_id = Column(Integer,ForeignKey("users.id"),primary_key=True)
    role = Column(Enum(enum_role),nullable=False)
    joined_at =Column(DateTime,default=datetime.utcnow, nullable=False)

    club = relationship("Clubs",back_populates="members")
    user = relationship("Users",back_populates="club_members")