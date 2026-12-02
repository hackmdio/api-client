from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetNoteVersionsMeta")


@_attrs_define
class GetNoteVersionsMeta:
    """
    Attributes:
        total_pages (float):
        total (float):
        limit (float):
        page (float):
    """

    total_pages: float
    total: float
    limit: float
    page: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_pages = self.total_pages

        total = self.total

        limit = self.limit

        page = self.page

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_pages": total_pages,
                "total": total,
                "limit": limit,
                "page": page,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_pages = d.pop("total_pages")

        total = d.pop("total")

        limit = d.pop("limit")

        page = d.pop("page")

        get_note_versions_meta = cls(
            total_pages=total_pages,
            total=total,
            limit=limit,
            page=page,
        )

        get_note_versions_meta.additional_properties = d
        return get_note_versions_meta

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
