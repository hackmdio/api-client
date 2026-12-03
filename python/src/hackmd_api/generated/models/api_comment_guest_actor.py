from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.api_comment_guest_actor_kind import ApiCommentGuestActorKind

T = TypeVar("T", bound="ApiCommentGuestActor")


@_attrs_define
class ApiCommentGuestActor:
    """
    Attributes:
        kind (ApiCommentGuestActorKind):
        display_name (str):
    """

    kind: ApiCommentGuestActorKind
    display_name: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "displayName": display_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ApiCommentGuestActorKind(d.pop("kind"))

        display_name = d.pop("displayName")

        api_comment_guest_actor = cls(
            kind=kind,
            display_name=display_name,
        )

        return api_comment_guest_actor
