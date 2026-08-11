from database import Base
from sqlalchemy import Column, Integer, String, Boolean,ForeignKey


class Users(Base):
    __tablename__ = "users"

    id=Column(Integer,primary_key=True,index=True)
    username=Column(String,nullable=False)
    email=Column(String,nullable=False)
    hasspassword=Column(String,nullable=False)
    role=Column(String,default="user")
    is_active=Column(Boolean,default=True)


class Todos(Base):
    __tablename__ = "todos"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)
    description=Column(String,nullable=False)
    priority=Column(Integer,nullable=False)
    owner=Column(Integer,ForeignKey("users.id"),nullable=False)


