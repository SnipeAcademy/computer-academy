"""Login endpoint that issues bearer tokens for the hardcoded admins."""

from fastapi import APIRouter, Form, HTTPException, status

from app import schemas
from app.security import authenticate_admin, create_access_token


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/token", response_model=schemas.Token)
def login(username: str = Form(), password: str = Form()):
    """Exchange an admin username/password for a bearer token."""
    if not authenticate_admin(username, password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(username)
    return schemas.Token(access_token=access_token, token_type="bearer")
