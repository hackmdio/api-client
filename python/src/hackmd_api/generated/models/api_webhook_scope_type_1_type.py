from enum import StrEnum


class ApiWebhookScopeType1Type(StrEnum):
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
