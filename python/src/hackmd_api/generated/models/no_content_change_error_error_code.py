from enum import StrEnum


class NoContentChangeErrorErrorCode(StrEnum):
    NO_CONTENT_CHANGE = "no_content_change"

    def __str__(self) -> str:
        return str(self.value)
