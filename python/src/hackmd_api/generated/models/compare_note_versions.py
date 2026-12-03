from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompareNoteVersions")


@_attrs_define
class CompareNoteVersions:
    """
    Attributes:
        unified_diff (str):
    """

    unified_diff: str

    def to_dict(self) -> dict[str, Any]:
        unified_diff = self.unified_diff

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "unified_diff": unified_diff,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unified_diff = d.pop("unified_diff")

        compare_note_versions = cls(
            unified_diff=unified_diff,
        )

        return compare_note_versions
