from enum import StrEnum


class ApiCommentTeamActorKind(StrEnum):
    TEAM = "team"

    def __str__(self) -> str:
        return str(self.value)
