from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_note_versions_meta import GetNoteVersionsMeta
    from ..models.note_version_metadata import NoteVersionMetadata


T = TypeVar("T", bound="GetNoteVersions")


@_attrs_define
class GetNoteVersions:
    """
    Attributes:
        data (list[NoteVersionMetadata]):
        meta (GetNoteVersionsMeta):
    """

    data: list[NoteVersionMetadata]
    meta: GetNoteVersionsMeta

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "meta": meta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_note_versions_meta import GetNoteVersionsMeta  # noqa: PLC0415
        from ..models.note_version_metadata import NoteVersionMetadata  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = NoteVersionMetadata.from_dict(data_item_data)

            data.append(data_item)

        meta = GetNoteVersionsMeta.from_dict(d.pop("meta"))

        get_note_versions = cls(
            data=data,
            meta=meta,
        )

        return get_note_versions
