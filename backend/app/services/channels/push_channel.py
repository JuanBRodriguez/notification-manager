import json
import re
from datetime import timezone, datetime

from app.models.notification import NotificationStatus
from app.services.channels.base import NotificationChannelStrategy, DeliveryResult, ChannelValidationError


class PushChannelStrategy(NotificationChannelStrategy):
    def send(self, title: str, content: str, recipient: str) -> DeliveryResult:
        if not re.match(r"^[A-Za-z0-9_\-:]{16,255}$", recipient):
            raise ChannelValidationError("Invalid push notification token provided.")

        sent_at = datetime.now(timezone.utc)
        delivery_detail = json.dumps({
            "device_token": recipient,
            "title": title,
            "body": content,
            "delivery_status": "delivered",
        })
        return DeliveryResult(status=NotificationStatus.SENT, sent_at=sent_at, delivery_detail=delivery_detail)
