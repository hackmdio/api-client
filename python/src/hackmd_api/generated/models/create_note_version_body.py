from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateNoteVersionBody")


@_attrs_define
class CreateNoteVersionBody:
    """
    Attributes:
        name (str):
        base (str | Unset): Saved content to name. Accepts note_content or version:{id}. Default: 'note_content'.
        description (str | Unset):
    """

    name: str
    base: str | Unset = "note_content"
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        base = self.base

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if base is not UNSET:
            field_dict["base"] = base
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        base = d.pop("base", UNSET)

        description = d.pop("description", UNSET)

        create_note_version_body = cls(
            name=name,
            base=base,
            description=description,
        )

        return create_note_version_body
