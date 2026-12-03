from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.team_visibility_type import TeamVisibilityType

T = TypeVar("T", bound="Team")


@_attrs_define
class Team:
    """
    Attributes:
        id (str):
        owner_id (None | str):
        name (str):
        logo (str):
        path (str):
        description (None | str):
        visibility (TeamVisibilityType):
        upgraded (bool):
        created_at (float):
    """

    id: str
    owner_id: None | str
    name: str
    logo: str
    path: str
    description: None | str
    visibility: TeamVisibilityType
    upgraded: bool
    created_at: float

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        owner_id: None | str
        owner_id = self.owner_id

        name = self.name

        logo = self.logo

        path = self.path

        description: None | str
        description = self.description

        visibility = self.visibility.value

        upgraded = self.upgraded

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "ownerId": owner_id,
                "name": name,
                "logo": logo,
                "path": path,
                "description": description,
                "visibility": visibility,
                "upgraded": upgraded,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_owner_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_id = _parse_owner_id(d.pop("ownerId"))

        name = d.pop("name")

        logo = d.pop("logo")

        path = d.pop("path")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        visibility = TeamVisibilityType(d.pop("visibility"))

        upgraded = d.pop("upgraded")

        created_at = d.pop("createdAt")

        team = cls(
            id=id,
            owner_id=owner_id,
            name=name,
            logo=logo,
            path=path,
            description=description,
            visibility=visibility,
            upgraded=upgraded,
            created_at=created_at,
        )

        return team
