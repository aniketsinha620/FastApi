import model
from model import Todos
from router import auth
from typing import Annotated
from sqlalchemy.orm import Session
from pydantic import BaseModel,Field
from router.auth import get_current_user
from fastapi import FastAPI,Depends,status
from database import Base, engine,SessionLocal
app = FastAPI()

@app.get("/")
def health_check_up():
    return {"message":"Server is up and running!"} 

model.Base.metadata.create_all(bind=engine)
app.include_router(auth.router)

def get_db_connection():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_connection_injection=Annotated[Session,Depends(get_db_connection)]
verify_user=Annotated[dict,Depends(get_current_user)]


class Todo(BaseModel):
    title:str=Field(max_length=100,min_length=3)
    description:str=Field(max_length=100,min_length=10)
    priority:int=Field(ge=1,le=5)



@app.get("/todos/all",status_code=status.HTTP_200_OK)
def get_all_todos(db:db_connection_injection):
    return db.query(Todos).all()


@app.post("/todos/add",status_code=status.HTTP_201_CREATED)
def add_todos(user:verify_user,db:db_connection_injection,todo_request:Todo):
    new_todo=Todos(**todo_request.model_dump(),owner=user.get('id'))

    db.add(new_todo)
    db.commit()


