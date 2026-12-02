from enum import StrEnum


class VersionAlreadyNamedErrorErrorCode(StrEnum):
    VERSION_ALREADY_NAMED = "version_already_named"

    def __str__(self) -> str:
        return str(self.value)
