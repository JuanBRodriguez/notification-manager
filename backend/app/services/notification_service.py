from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationUpdate, NotificationResponse
from app.services.channels import ChannelValidationError, NotificationChannelFactory


def _get_owned_notification(
        notification_id: int, user_id: int, db_session: Session
) -> Notification:
    notification = db_session.get(Notification, notification_id)

    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Notification with ID {notification_id} not found for user {user_id}."
        )
    if notification.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"User {user_id} does not have access to notification {notification_id}."
        )
    return notification


def create_notification(notification_data: NotificationCreate, user_id: int,
                        db_session: Session) -> NotificationResponse:
    try:
        strategy = NotificationChannelFactory.get_strategy(notification_data.channel)
        result = strategy.send(notification_data.title, notification_data.content, notification_data.recipient)
        notification = Notification(
            user_id=user_id,
            status=result.status,
            title=notification_data.title,
            content=notification_data.content,
            recipient=notification_data.recipient,
            delivery_detail=result.delivery_detail,
            channel=notification_data.channel,
            sent_at=result.sent_at
        )
        db_session.add(notification)
        db_session.commit()
        db_session.refresh(notification)
        return NotificationResponse.model_validate(notification)
    except ChannelValidationError as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )


def get_user_notifications(user_id: int, db_session: Session) -> list[NotificationResponse]:
    stmt = select(Notification).where(Notification.user_id == user_id).order_by(Notification.created_at.desc())
    notif = list(db_session.scalars(stmt).all())
    return [NotificationResponse.model_validate(notification) for notification in notif]


def update_notification(notification_id: int, update_data: NotificationUpdate, user_id: int,
                        db_session: Session) -> NotificationResponse:
    notification = _get_owned_notification(notification_id, user_id, db_session)

    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(notification, key, value)
    try:
        strategy = NotificationChannelFactory.get_strategy(notification.channel)
        result = strategy.send(notification.title, notification.content, notification.recipient)
        notification.status = result.status
        notification.delivery_detail = result.delivery_detail
        notification.sent_at = result.sent_at
        db_session.add(notification)
        db_session.commit()
        db_session.refresh(notification)
    except ChannelValidationError as e:
        db_session.rollback()
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail=str(e)
        )

    return NotificationResponse.model_validate(notification)


def delete_notification(notification_id: int, user_id: int, db_session: Session) -> None:
    notification = _get_owned_notification(notification_id, user_id, db_session)
    db_session.delete(notification)
    db_session.commit()
    return None
