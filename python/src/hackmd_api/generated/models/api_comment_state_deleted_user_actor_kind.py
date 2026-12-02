from enum import StrEnum


class ApiCommentStateDeletedUserActorKind(StrEnum):
    DELETED_USER = "deleted_user"

    def __str__(self) -> str:
        return str(self.value)
