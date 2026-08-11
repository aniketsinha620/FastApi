from model import Users
from typing import Annotated
from sqlalchemy.orm import Session
from pydantic import BaseModel,Field
from passlib.context import CryptContext
from database import Base, engine,SessionLocal
from fastapi import APIRouter,status,Depends,HTTPException

def get_db_connection():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

router=APIRouter()
db_connection_injection=Annotated[Session,Depends(get_db_connection)]
bcrypt_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

class userRequest(BaseModel):
    username:str=Field(max_length=100,min_length=3)
    email:str=Field(max_length=100,min_length=3)
    password:str=Field(max_length=100,min_length=8)
    is_active:bool=True

@router.get("/auth")
def auth():
    return{"message":"hello from auth router"}


@router.post("/auth",status_code=status.HTTP_201_CREATED)
def create_user(db:db_connection_injection,userRequest:userRequest):
    new_User=Users(
        username=userRequest.username,
        email=userRequest.email,
        hasspassword=bcrypt_context.hash(userRequest.password),
        is_active=userRequest.is_active
    )

    db.add(new_User)
    db.commit()


@router.get("/auth/all",status_code=status.HTTP_200_OK)
def get_all_users(db:db_connection_injection):
    return db.query(Users).all()


@router.delete("/auth/delete/{id}",status_code=status.HTTP_200_OK)
def delete_user(db:db_connection_injection,id:int):
    user=db.query(Users).filter(Users.id==id).first()
    if not user:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id {id} not found"
            )

    db.delete(user)
    db.commit()

