from enum import StrEnum


class ApiWebhookDeliveryAttemptKind(StrEnum):
    EVENT = "event"
    PING = "ping"

    def __str__(self) -> str:
        return str(self.value)
