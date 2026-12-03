from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.note_version_name_source import NoteVersionNameSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.note_version_user import NoteVersionUser


T = TypeVar("T", bound="NoteVersion")


@_attrs_define
class NoteVersion:
    """
    Attributes:
        id (str):
        name (str):
        name_source (NoteVersionNameSource):
        created_at (str):
        created_by (None | NoteVersionUser):
        authorship (list[NoteVersionUser]):
        content_available (bool):
        description (None | str | Unset):
        content (str | Unset):
    """

    id: str
    name: str
    name_source: NoteVersionNameSource
    created_at: str
    created_by: None | NoteVersionUser
    authorship: list[NoteVersionUser]
    content_available: bool
    description: None | str | Unset = UNSET
    content: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.note_version_user import NoteVersionUser  # noqa: PLC0415

        id = self.id

        name = self.name

        name_source = self.name_source.value

        created_at = self.created_at

        created_by: dict[str, Any] | None
        if isinstance(self.created_by, NoteVersionUser):
            created_by = self.created_by.to_dict()
        else:
            created_by = self.created_by

        authorship = []
        for authorship_item_data in self.authorship:
            authorship_item = authorship_item_data.to_dict()
            authorship.append(authorship_item)

        content_available = self.content_available

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        content = self.content

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "name_source": name_source,
                "created_at": created_at,
                "created_by": created_by,
                "authorship": authorship,
                "content_available": content_available,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if content is not UNSET:
            field_dict["content"] = content

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.note_version_user import NoteVersionUser  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        name_source = NoteVersionNameSource(d.pop("name_source"))

        created_at = d.pop("created_at")

        def _parse_created_by(data: object) -> None | NoteVersionUser:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_by_type_1 = NoteVersionUser.from_dict(data)

                return created_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NoteVersionUser, data)

        created_by = _parse_created_by(d.pop("created_by"))

        authorship = []
        _authorship = d.pop("authorship")
        for authorship_item_data in _authorship:
            authorship_item = NoteVersionUser.from_dict(authorship_item_data)

            authorship.append(authorship_item)

        content_available = d.pop("content_available")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        content = d.pop("content", UNSET)

        note_version = cls(
            id=id,
            name=name,
            name_source=name_source,
            created_at=created_at,
            created_by=created_by,
            authorship=authorship,
            content_available=content_available,
            description=description,
            content=content,
        )

        return note_version
