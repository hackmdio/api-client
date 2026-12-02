from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUserFolderBody")


@_attrs_define
class CreateUserFolderBody:
    """
    Attributes:
        color (str | Unset): Folder display color in hexadecimal format.
            Accepts `#RGB`, `#RGBA`, `#RRGGBB`, or `#RRGGBBAA`. Example: #FF6B6B.
        icon (str | Unset): Folder icon as an emoji unified codepoint string.
            Examples: `1F525` (🔥), `2764-FE0F` (❤️). Example: 1F525.
        description (str | Unset):
        parent_folder_id (str | Unset):
        name (str | Unset): Folder name. Example: Engineering.
    """

    color: str | Unset = UNSET
    icon: str | Unset = UNSET
    description: str | Unset = UNSET
    parent_folder_id: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color = self.color

        icon = self.icon

        description = self.description

        parent_folder_id = self.parent_folder_id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if color is not UNSET:
            field_dict["color"] = color
        if icon is not UNSET:
            field_dict["icon"] = icon
        if description is not UNSET:
            field_dict["description"] = description
        if parent_folder_id is not UNSET:
            field_dict["parentFolderId"] = parent_folder_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color = d.pop("color", UNSET)

        icon = d.pop("icon", UNSET)

        description = d.pop("description", UNSET)

        parent_folder_id = d.pop("parentFolderId", UNSET)

        name = d.pop("name", UNSET)

        create_user_folder_body = cls(
            color=color,
            icon=icon,
            description=description,
            parent_folder_id=parent_folder_id,
            name=name,
        )

        create_user_folder_body.additional_properties = d
        return create_user_folder_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
