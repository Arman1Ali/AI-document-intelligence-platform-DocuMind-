from datetime import datetime, timezone, timedelta
import bcrypt
import jwt
from app.core.config import settings


def hash_password( password: str ) -> str:
    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
    return hashed.decode("utf-8")

def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw( password.encode("utf-8"), hashed_password.encode("utf-8"))

def create_access_token(user_id: int) -> str :
    expire = datetime.now(timezone.utc) + timedelta( minutes= settings.access_token_expire_minutes )
    payload = { "sub": str(user_id) , "exp": expire}
    return jwt.encode( payload, settings.secret_key, settings.algorithm)