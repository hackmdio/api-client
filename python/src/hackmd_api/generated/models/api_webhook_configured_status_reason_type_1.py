from enum import StrEnum


class ApiWebhookConfiguredStatusReasonType1(StrEnum):
    SCOPE_DELETED = "scope_deleted"

    def __str__(self) -> str:
        return str(self.value)
