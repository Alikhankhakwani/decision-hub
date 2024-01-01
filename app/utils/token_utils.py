# token_utils.py
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
import jwt
from .. import config as con

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None  # Token has expired
    except jwt.InvalidTokenError:
        return None  # Invalid token

def verify_credentials(username: str, password: str):
    return username == con.SECRET_USERNAME and password == con.SECRET_PASSWORD

async def verify_current_token(token: str = Depends(verify_token)):
    if not token:
        raise HTTPException(status_code=401, detail="Invalid token")
    return token