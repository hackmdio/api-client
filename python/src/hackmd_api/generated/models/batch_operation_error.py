from enum import StrEnum


class BatchOperationError(StrEnum):
    INTERNAL_ERROR = "INTERNAL_ERROR"
    NOT_FOUND = "NOT_FOUND"
    PERMISSION_DENIED = "PERMISSION_DENIED"

    def __str__(self) -> str:
        return str(self.value)
