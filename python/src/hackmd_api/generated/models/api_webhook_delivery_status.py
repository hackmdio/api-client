from enum import StrEnum


class ApiWebhookDeliveryStatus(StrEnum):
    FAILED = "failed"
    SKIPPED = "skipped"
    SUCCESS = "success"

    def __str__(self) -> str:
        return str(self.value)
