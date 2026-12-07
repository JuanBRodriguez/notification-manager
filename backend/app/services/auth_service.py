from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password, create_access_token
from app.models.user import User
from app.schemas.auth import LoginRequest, TokenResponse
from app.schemas.user import UserCreate, UserResponse


def register_user(user_in: UserCreate, db: Session) -> UserResponse:
    normalized_email = user_in.email.lower()
    # Check if the user already exists
    existing_user = db.scalar(select(User).where(User.email == normalized_email))
    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    # Hash the password
    hashed_password = hash_password(user_in.password)

    # Create a new user instance
    new_user = User(email=normalized_email, hashed_password=hashed_password)

    # Add the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return UserResponse.model_validate(new_user)


def login_user(login_request: LoginRequest, db: Session) -> TokenResponse:
    normalized_email = login_request.email.lower()
    user = db.scalar(select(User).where(User.email == normalized_email))
    if not user or not verify_password(login_request.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    access_token = create_access_token(user.id)
    return TokenResponse(access_token=access_token, token_type="bearer")
