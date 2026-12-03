from enum import StrEnum


class ApiCommentStatus(StrEnum):
    HIDDEN = "hidden"
    OPEN = "open"

    def __str__(self) -> str:
        return str(self.value)
