from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApiTrashNote")


@_attrs_define
class ApiTrashNote:
    """
    Attributes:
        id (str):
        title (str):
        tags (list[str]):
        deleted_at (float):
        owner_id (str):
        team_id (None | str):
        short_id (str):
        publish_type (str):
        permanent_deleted_at (float | None):
    """

    id: str
    title: str
    tags: list[str]
    deleted_at: float
    owner_id: str
    team_id: None | str
    short_id: str
    publish_type: str
    permanent_deleted_at: float | None

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        tags = self.tags

        deleted_at = self.deleted_at

        owner_id = self.owner_id

        team_id: None | str
        team_id = self.team_id

        short_id = self.short_id

        publish_type = self.publish_type

        permanent_deleted_at: float | None
        permanent_deleted_at = self.permanent_deleted_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "tags": tags,
                "deletedAt": deleted_at,
                "ownerId": owner_id,
                "teamId": team_id,
                "shortId": short_id,
                "publishType": publish_type,
                "permanentDeletedAt": permanent_deleted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        tags = cast(list[str], d.pop("tags"))

        deleted_at = d.pop("deletedAt")

        owner_id = d.pop("ownerId")

        def _parse_team_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_id = _parse_team_id(d.pop("teamId"))

        short_id = d.pop("shortId")

        publish_type = d.pop("publishType")

        def _parse_permanent_deleted_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        permanent_deleted_at = _parse_permanent_deleted_at(d.pop("permanentDeletedAt"))

        api_trash_note = cls(
            id=id,
            title=title,
            tags=tags,
            deleted_at=deleted_at,
            owner_id=owner_id,
            team_id=team_id,
            short_id=short_id,
            publish_type=publish_type,
            permanent_deleted_at=permanent_deleted_at,
        )

        return api_trash_note
