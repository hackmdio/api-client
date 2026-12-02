from enum import StrEnum


class SuggestEditPermissionType(StrEnum):
    DISABLED = "disabled"
    FORBIDDEN = "forbidden"
    OWNERS = "owners"
    SIGNED_IN_USERS = "signed_in_users"

    def __str__(self) -> str:
        return str(self.value)
