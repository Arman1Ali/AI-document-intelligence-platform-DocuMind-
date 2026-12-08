from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.user import UserResponse, UserCreate, Token
from app.database.connection import get_db
from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User
from sqlalchemy.orm import Session






router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@router.post("/register", response_model=UserResponse, status_code= status.HTTP_201_CREATED)
def register( data:UserCreate, db: Session= Depends(get_db) ):
    existing=  db.query(User).filter( User.email == data.email).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="email is already registered"
        )
    user = User(
        email= data.email,
        hashed_password= hash_password(data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model= Token)
def login( form:OAuth2PasswordRequestForm = Depends() , db: Session= Depends(get_db) ):

    user = db.query(User).filter( User.email == form.username).first()

    if not user or not verify_password( form.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_access_token(user.id))