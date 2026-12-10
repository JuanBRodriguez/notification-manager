from app.services.channels.base import NotificationChannelStrategy, ChannelValidationError


class NotificationChannelFactory:
    _strategies: dict[str, type[NotificationChannelStrategy]] = {}

    @classmethod
    def register_strategy(cls, channel: str, strategy: type[NotificationChannelStrategy]) -> None:
        cls._strategies[channel] = strategy

    @classmethod
    def get_strategy(cls, channel: str) -> NotificationChannelStrategy:
        strategy = cls._strategies.get(channel)
        if not strategy:
            raise ChannelValidationError(f"No strategy registered for channel: {channel}")
        return strategy()
