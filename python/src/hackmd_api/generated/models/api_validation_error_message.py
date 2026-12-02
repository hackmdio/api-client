from enum import StrEnum


class ApiValidationErrorMessage(StrEnum):
    VALIDATION_FAILED = "Validation Failed"

    def __str__(self) -> str:
        return str(self.value)
