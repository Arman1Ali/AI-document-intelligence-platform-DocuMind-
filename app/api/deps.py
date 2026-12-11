from fastapi import Depends,status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.user import User
from app.core.config import settings
import jwt

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user( token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode( token, settings.secret_key, settings.algorithm )
        user_id = payload.get("sub")
        if  user_id is None:
            raise credentials_error
        
    
    except jwt.InvalidTokenError:
        raise credentials_error
    
    user = db.get(User, int(user_id))
    if user is None:
        raise credentials_error
        
    return user

    
