from fastapi import Depends, HTTPException
from datetime import datetime, timedelta
import os
import jwt


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode, os.getenv("SECRET_KEY"), algorithm=os.getenv("ALGORITHM")
    )
    return encoded_jwt


def verify_token(token: str):
    try:
        payload = jwt.decode(
            token, os.getenv("SECRET_KEY"), algorithms=[os.getenv("ALGORITHM")]
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


def verify_credentials(username: str, password: str):
    return (
        username == os.getenv("SECRET_USERNAME")
        and password == os.getenv("SECRET_PASSWORD")
        # and auth_key == os.getenv("AUTH_KEY")
    )


async def verify_current_token(token: str = Depends(verify_token)):
    return token
