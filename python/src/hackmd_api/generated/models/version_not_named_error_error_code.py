from enum import StrEnum


class VersionNotNamedErrorErrorCode(StrEnum):
    VERSION_NOT_NAMED = "version_not_named"

    def __str__(self) -> str:
        return str(self.value)
