from enum import StrEnum


class NotePermissionRole(StrEnum):
    GUEST = "guest"
    OWNER = "owner"
    SIGNED_IN = "signed_in"

    def __str__(self) -> str:
        return str(self.value)
