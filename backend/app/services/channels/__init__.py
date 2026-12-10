from app.models.notification import NotificationChannel
from app.services.channels.base import ChannelValidationError, DeliveryResult, NotificationChannelStrategy
from app.services.channels.email_channel import EmailChannelStrategy
from app.services.channels.factory import NotificationChannelFactory
from app.services.channels.push_channel import PushChannelStrategy
from app.services.channels.sms_channel import SmsChannelStrategy

NotificationChannelFactory.register_strategy(NotificationChannel.EMAIL, EmailChannelStrategy)
NotificationChannelFactory.register_strategy(NotificationChannel.SMS, SmsChannelStrategy)
NotificationChannelFactory.register_strategy(NotificationChannel.PUSH, PushChannelStrategy)

__all__ = [
    "ChannelValidationError", "DeliveryResult", "NotificationChannelStrategy", "EmailChannelStrategy",
    "SmsChannelStrategy", "PushChannelStrategy", "NotificationChannelFactory"
]
