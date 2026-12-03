from enum import StrEnum


class ApiWebhookEventDeliveryMode(StrEnum):
    ALL_SUPPORTED_EVENTS = "all_supported_events"

    def __str__(self) -> str:
        return str(self.value)
