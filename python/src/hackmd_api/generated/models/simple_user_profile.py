from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SimpleUserProfile")


@_attrs_define
class SimpleUserProfile:
    """
    Attributes:
        name (str):
        user_path (str):
        photo (str):
        biography (None | str):
    """

    name: str
    user_path: str
    photo: str
    biography: None | str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        user_path = self.user_path

        photo = self.photo

        biography: None | str
        biography = self.biography

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "userPath": user_path,
                "photo": photo,
                "biography": biography,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        user_path = d.pop("userPath")

        photo = d.pop("photo")

        def _parse_biography(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        biography = _parse_biography(d.pop("biography"))

        simple_user_profile = cls(
            name=name,
            user_path=user_path,
            photo=photo,
            biography=biography,
        )

        return simple_user_profile
