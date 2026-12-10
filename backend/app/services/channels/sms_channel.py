import re
from datetime import timezone, datetime

from app.models.notification import NotificationStatus
from app.services.channels.base import NotificationChannelStrategy, DeliveryResult, ChannelValidationError

MAX_CONTENT_LENGTH = 160


class SmsChannelStrategy(NotificationChannelStrategy):
    def send(self, title: str, content: str, recipient: str) -> DeliveryResult:
        if not re.match(r"^\+?[0-9]{7,15}$", recipient):
            raise ChannelValidationError("Invalid phone number provided.")
        if len(content) > MAX_CONTENT_LENGTH:
            raise ChannelValidationError(f"Content exceeds maximum length of {MAX_CONTENT_LENGTH} characters.")

        # Here you would implement the actual SMS sending logic.
        # For demonstration purposes, we'll just simulate a successful send.
        sent_at = datetime.now(timezone.utc)
        delivery_detail = f"SMS sent to {recipient} with title '{title}' and content '{content}' in {len(content)} characters. At {sent_at.isoformat()}"
        return DeliveryResult(status=NotificationStatus.SENT, sent_at=sent_at, delivery_detail=delivery_detail)
