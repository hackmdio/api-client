from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_comment_team_actor_kind import ApiCommentTeamActorKind

T = TypeVar("T", bound="ApiCommentTeamActor")


@_attrs_define
class ApiCommentTeamActor:
    """
    Attributes:
        kind (ApiCommentTeamActorKind):
        team_id (UUID):
        display_name (str):
    """

    kind: ApiCommentTeamActorKind
    team_id: UUID
    display_name: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        team_id = str(self.team_id)

        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "teamId": team_id,
                "displayName": display_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ApiCommentTeamActorKind(d.pop("kind"))

        team_id = UUID(d.pop("teamId"))

        display_name = d.pop("displayName")

        api_comment_team_actor = cls(
            kind=kind,
            team_id=team_id,
            display_name=display_name,
        )

        return api_comment_team_actor
