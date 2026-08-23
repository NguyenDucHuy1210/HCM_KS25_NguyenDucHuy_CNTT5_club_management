from app.db.database import Base
from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from enum import Enum as AsEnum

class enum_status(str, AsEnum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"

class enum_priority(str, AsEnum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

class Club_Activities(Base):
    __tablename__ ="club_activities"
    id = Column(Integer, autoincrement=True, primary_key=True)
    club_id = Column(Integer, ForeignKey("clubs.id"),nullable=False, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(Text,nullable=True)
    assignee_id = Column(Integer, ForeignKey("users.id"),nullable=False, primary_key=True)
    status = Column(Enum(enum_status), nullable=False)
    priority = Column(Enum(enum_priority),nullable=False)
    due_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False)

    club = relationship("Clubs",back_populates="activities")
    assignee = relationship("Users",back_populates="assigned_activities")

