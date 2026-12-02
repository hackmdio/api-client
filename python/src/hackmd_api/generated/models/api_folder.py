from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApiFolder")


@_attrs_define
class ApiFolder:
    """
    Attributes:
        id (str):
        name (str): Folder name. Example: Engineering.
        description (None | str):
        icon (None | str):
        color (None | str):
        parent_folder_id (None | str):
        created_at (float):
        updated_at (float):
    """

    id: str
    name: str
    description: None | str
    icon: None | str
    color: None | str
    parent_folder_id: None | str
    created_at: float
    updated_at: float

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description: None | str
        description = self.description

        icon: None | str
        icon = self.icon

        color: None | str
        color = self.color

        parent_folder_id: None | str
        parent_folder_id = self.parent_folder_id

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "icon": icon,
                "color": color,
                "parentFolderId": parent_folder_id,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))

        def _parse_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color = _parse_color(d.pop("color"))

        def _parse_parent_folder_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_folder_id = _parse_parent_folder_id(d.pop("parentFolderId"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        api_folder = cls(
            id=id,
            name=name,
            description=description,
            icon=icon,
            color=color,
            parent_folder_id=parent_folder_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        return api_folder
