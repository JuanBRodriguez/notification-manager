from datetime import datetime
from abc import ABC, abstractmethod
from notification.service import NotificationService
from pydantic.dataclasses import dataclass
from app.models.notification import Notification, NotificationChannel, NotificationStatus


class ChannelValidationError(Exception):
    """Exception raised for errors in the channel validation."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)


@dataclass(frozen=True)
class DeliveryResult:
    status: NotificationStatus
    sent_at: datetime
    delivery_detail: str


class NotificationChannelStrategy(ABC):
    @abstractmethod
    def send(self, title: str, content: str, recipient: str) -> DeliveryResult:
        """Send a notification and return the delivery result."""
        pass
