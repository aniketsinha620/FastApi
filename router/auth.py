from model import Users
from typing import Annotated
from sqlalchemy.orm import Session
from pydantic import BaseModel,Field
from passlib.context import CryptContext
from database import Base, engine,SessionLocal
from fastapi import APIRouter,status,Depends,HTTPException
from datetime import timedelta,datetime,timezone
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import jwt,JWTError


SECRET="12gcxhftdchjgdgPNDEZUN3456789sdfrtyuhvmvcvdfsrrfgvcbvxzdsw74sd6tcykmdvgw"
ALGORITHM="HS256"

def get_db_connection():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

router=APIRouter(
    prefix='/auth',
    tags=['auth']
)



db_connection_injection=Annotated[Session,Depends(get_db_connection)]
bcrypt_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

class userRequest(BaseModel):
    username:str=Field(max_length=100,min_length=3)
    email:str=Field(max_length=100,min_length=3)
    password:str=Field(max_length=100,min_length=8)
    is_active:bool=True

def authenticateUser(username,password,db):
    user=db.query(Users).filter(Users.username==username).first()

    if not user:
        return HTTPException(500,"USER NOT FOUND")

    is_verify=bcrypt_context.verify(password,user.hasspassword)

    if not is_verify:
        raise HTTPException(
            status_code=401,
            detail="INVALID PASSWORD"
        )
    return {
        "message": "Login successful",
        "user":user,
        "userID":user.id,
        "username":user.username
    }


def create_access_token(username:str,user_id:int,expire_delta:timedelta):
    encode={
        'sub':username,
        'id':user_id
    }

    expires=datetime.now(timezone.utc)+expire_delta

    encode.update({'exp':expires})
    return jwt.encode(encode,SECRET,algorithm=ALGORITHM)

oauth2_bearer=OAuth2PasswordBearer(tokenUrl='auth/token')

async def get_current_user(token:Annotated[str,Depends(oauth2_bearer)]):
    try:
        print("get_current_user is called")
        payload=jwt.decode(token,SECRET,algorithms=[ALGORITHM])

        username:str=payload.get('sub')
        id:int=payload.get('id')


        if not username or not id:
            raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        message="could not validate user"
                    )


        return({"username":username,"id":id})

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            message="could not validate user"
        )



@router.get("/")
def auth():
    return{"message":"hello from auth router"}


@router.post("/",status_code=status.HTTP_201_CREATED)
def create_user(db:db_connection_injection,userRequest:userRequest):
    new_User=Users(
        username=userRequest.username,
        email=userRequest.email,
        hasspassword=bcrypt_context.hash(userRequest.password),
        is_active=userRequest.is_active
    )

    db.add(new_User)
    db.commit()


@router.get("/all",status_code=status.HTTP_200_OK)
def get_all_users(db:db_connection_injection):
    return db.query(Users).all()


@router.delete("/delete/{id}",status_code=status.HTTP_200_OK)
def delete_user(db:db_connection_injection,id:int):
    user=db.query(Users).filter(Users.id==id).first()
    if not user:
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id {id} not found"
            )

    db.delete(user)
    db.commit()


@router.post("/login",status_code=status.HTTP_200_OK)
def login_user(db:db_connection_injection,form_data:Annotated[OAuth2PasswordRequestForm,Depends()]):
    user=authenticateUser(form_data.username,form_data.password,db)

    if not user:
        raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    message="could not validate user"
                )
    
    accessToken=create_access_token(user.get('username'),user.get('userID'),timedelta(minutes=30))
    return {
        **user,
        "accessToken":accessToken
    }
