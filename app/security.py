"""Hardcoded admin authentication and JWT bearer tokens."""

from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

SECRET_KEY = "change-this-secret-key-for-a-real-deployment"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# The only two accounts allowed to use this API. No endpoint ever returns this.
ADMINS: dict[str, str] = {
    "admin": "admin123",
    "superadmin": "super123",
}

bearer_scheme = HTTPBearer()


def authenticate_admin(username: str, password: str) -> bool:
    """Check a username/password pair against the hardcoded admins."""
    return ADMINS.get(username) == password


def create_access_token(username: str) -> str:
    """Issue a signed JWT identifying an admin, valid for a limited time."""
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {"sub": username, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_admin(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
) -> str:
    """Decode the bearer token and return the admin username, or reject the request."""
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        raise credentials_error

    username = payload.get("sub")
    if username not in ADMINS:
        raise credentials_error

    return username
