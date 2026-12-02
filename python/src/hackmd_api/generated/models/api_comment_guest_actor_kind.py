from enum import StrEnum


class ApiCommentGuestActorKind(StrEnum):
    GUEST = "guest"

    def __str__(self) -> str:
        return str(self.value)
