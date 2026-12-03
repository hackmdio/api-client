from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.api_comment_deleted_user_actor_kind import ApiCommentDeletedUserActorKind

T = TypeVar("T", bound="ApiCommentDeletedUserActor")


@_attrs_define
class ApiCommentDeletedUserActor:
    """
    Attributes:
        kind (ApiCommentDeletedUserActorKind):
    """

    kind: ApiCommentDeletedUserActorKind

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ApiCommentDeletedUserActorKind(d.pop("kind"))

        api_comment_deleted_user_actor = cls(
            kind=kind,
        )

        return api_comment_deleted_user_actor
