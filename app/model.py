from sqlalchemy import Column, Integer, String, DateTime, Boolean,ForeignKey
from sqlalchemy.sql import func

from app.database import Base


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String, nullable=False)

class Task (Base):
    __tablename__ = "task"
    id = Column(Integer,primary_key=True)
    title = Column (String,nullable=False)
    description = Column(String)
    completed = Column(Boolean, default=False)
    priority = Column(Integer,)
    user_id = Column(Integer, ForeignKey("users.id"))
    estimated_duration = Column(Integer)
    actual_duration = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())
# class User_profile (Base):
#     __tablename__ = "user_profile"
#     user_id=Column()
#     display_name = Column(String,nullable=False)
#     streak = Column(Integer)
#     last_login = Column()
#     team = Column()