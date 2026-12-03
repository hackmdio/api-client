from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_comment_state_user_actor_kind import ApiCommentStateUserActorKind

T = TypeVar("T", bound="ApiCommentStateUserActor")


@_attrs_define
class ApiCommentStateUserActor:
    """
    Attributes:
        kind (ApiCommentStateUserActorKind):
        user_id (UUID):
        display_name (str):
    """

    kind: ApiCommentStateUserActorKind
    user_id: UUID
    display_name: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        user_id = str(self.user_id)

        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "userId": user_id,
                "displayName": display_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ApiCommentStateUserActorKind(d.pop("kind"))

        user_id = UUID(d.pop("userId"))

        display_name = d.pop("displayName")

        api_comment_state_user_actor = cls(
            kind=kind,
            user_id=user_id,
            display_name=display_name,
        )

        return api_comment_state_user_actor
