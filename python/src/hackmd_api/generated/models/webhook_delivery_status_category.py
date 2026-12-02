from enum import StrEnum


class WebhookDeliveryStatusCategory(StrEnum):
    DELIVERED = "delivered"
    DELIVERY_ISSUE = "delivery_issue"
    NOT_DELIVERED = "not_delivered"

    def __str__(self) -> str:
        return str(self.value)
