import re
from datetime import datetime, timezone

from app.models.notification import NotificationStatus
from app.services.channels.base import NotificationChannelStrategy, DeliveryResult, ChannelValidationError


class EmailChannelStrategy(NotificationChannelStrategy):
    def send(self, title: str, content: str, recipient: str) -> DeliveryResult:
        if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", recipient):
            raise ChannelValidationError("Invalid email address provided.")

        sent_at = datetime.now(timezone.utc)
        delivery_detail = f"""
            <html>
            <body>
            <h1>Title: {title}</h1>
            <p>To: {recipient}</p>
            <p>Content: {content}</p>
            <p>Sent at: {sent_at.isoformat()}</p>
            <p>Email sent successfully!</p>
            </body>
            </html>
        """.strip()
        return DeliveryResult(status=NotificationStatus.SENT, sent_at=sent_at, delivery_detail=delivery_detail)
