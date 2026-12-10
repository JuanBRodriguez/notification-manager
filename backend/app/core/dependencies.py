from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.db.database import get_db
from app.models.user import User

security_scheme = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
                     db: Session = Depends(get_db)) -> User:
    token = credentials.credentials
    try:
        data = decode_access_token(token)
        user_id = int(data["sub"])
        user = db.get(User, user_id)
        if not user:
            raise get_401_error("User not found")
        return user

    except (ValueError, TypeError, KeyError):
        raise get_401_error("Invalid or expired token")


def get_401_error(message: str = "Unauthorized") -> HTTPException:
    return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=message,
                         headers={"WWW-Authenticate": "Bearer"})
