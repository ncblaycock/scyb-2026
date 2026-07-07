from __future__ import annotations

import secrets
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


STATIC_USERNAME = "406_cadets"
STATIC_PASSWORD = "scyb_rulez"
SECRET_KEY = "change-me-in-a-real-project"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

bearer_scheme = HTTPBearer()


def verify_static_credentials(username: str, password: str) -> bool:
    valid_username = secrets.compare_digest(username, STATIC_USERNAME)
    valid_password = secrets.compare_digest(password, STATIC_PASSWORD)
    return valid_username and valid_password


def create_access_token(username: str) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": username, "exp": expires_at}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def require_jwt(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer_scheme)]
) -> str:
    invalid_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.PyJWTError as exc:
        raise invalid_error from exc

    username = payload.get("sub")
    if not isinstance(username, str) or not secrets.compare_digest(username, STATIC_USERNAME):
        raise invalid_error
    return username
