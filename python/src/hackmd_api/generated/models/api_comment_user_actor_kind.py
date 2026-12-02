from enum import StrEnum


class ApiCommentUserActorKind(StrEnum):
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
