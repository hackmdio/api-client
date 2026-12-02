from enum import StrEnum


class CreateWebhookDataScopeType1Type(StrEnum):
    FOLDER = "folder"

    def __str__(self) -> str:
        return str(self.value)
