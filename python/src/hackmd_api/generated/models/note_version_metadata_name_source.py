from enum import StrEnum


class NoteVersionMetadataNameSource(StrEnum):
    SYSTEM = "system"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
