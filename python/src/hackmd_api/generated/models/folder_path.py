from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="FolderPath")


@_attrs_define
class FolderPath:
    """
    Attributes:
        id (str):
        name (str):
        icon (None | str):
        color (None | str):
        parent_id (None | str):
        client_id (str):
    """

    id: str
    name: str
    icon: None | str
    color: None | str
    parent_id: None | str
    client_id: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        icon: None | str
        icon = self.icon

        color: None | str
        color = self.color

        parent_id: None | str
        parent_id = self.parent_id

        client_id = self.client_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "icon": icon,
                "color": color,
                "parentId": parent_id,
                "clientId": client_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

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

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parentId"))

        client_id = d.pop("clientId")

        folder_path = cls(
            id=id,
            name=name,
            icon=icon,
            color=color,
            parent_id=parent_id,
            client_id=client_id,
        )

        return folder_path
