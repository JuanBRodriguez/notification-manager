from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.notification import NotificationCreate, NotificationUpdate, NotificationResponse
from app.services.notification_service import create_notification, get_user_notifications, update_notification, \
    delete_notification

router = APIRouter(prefix="/notifications", tags=["Notifications"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create(notification_in: NotificationCreate, current_user: User = Depends(get_current_user),
           db: Session = Depends(get_db)) -> NotificationResponse:
    return create_notification(notification_in, current_user.id, db)


@router.get("")
def get_notifications(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> list[
    NotificationResponse]:
    return get_user_notifications(current_user.id, db)


@router.put("/{notification_id}")
def update(notification_id: int, notification_update: NotificationUpdate,
           current_user: User = Depends(get_current_user),
           db: Session = Depends(get_db)) -> NotificationResponse:
    return update_notification(notification_id, notification_update, current_user.id, db)


@router.delete("/{notification_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(notification_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> None:
    delete_notification(notification_id, current_user.id, db)
