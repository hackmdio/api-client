from enum import StrEnum


class ApiWebhookDeliveryPolicyStatus(StrEnum):
    NORMAL = "normal"
    SUPPRESSED = "suppressed"

    def __str__(self) -> str:
        return str(self.value)
