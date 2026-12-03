from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NoteVersionUser")


@_attrs_define
class NoteVersionUser:
    """
    Attributes:
        user_id (str):
        display_name (str):
        photo (str | Unset):
    """

    user_id: str
    display_name: str
    photo: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        display_name = self.display_name

        photo = self.photo

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "user_id": user_id,
                "display_name": display_name,
            }
        )
        if photo is not UNSET:
            field_dict["photo"] = photo

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = d.pop("user_id")

        display_name = d.pop("display_name")

        photo = d.pop("photo", UNSET)

        note_version_user = cls(
            user_id=user_id,
            display_name=display_name,
            photo=photo,
        )

        return note_version_user
