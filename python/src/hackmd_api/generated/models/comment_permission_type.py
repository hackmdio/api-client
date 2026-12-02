from enum import StrEnum


class CommentPermissionType(StrEnum):
    DISABLED = "disabled"
    EVERYONE = "everyone"
    FORBIDDEN = "forbidden"
    OWNERS = "owners"
    SIGNED_IN_USERS = "signed_in_users"

    def __str__(self) -> str:
        return str(self.value)
