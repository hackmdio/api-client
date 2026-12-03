from enum import StrEnum


class ApiQuotaErrorResponseErrorCode(StrEnum):
    QUOTA_EXCEEDED = "quota_exceeded"

    def __str__(self) -> str:
        return str(self.value)
