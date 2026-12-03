from enum import StrEnum


class ApiNoteFeaturesCitation(StrEnum):
    DISABLED = "disabled"
    SIGNED_IN_USERS = "signed_in_users"

    def __str__(self) -> str:
        return str(self.value)
