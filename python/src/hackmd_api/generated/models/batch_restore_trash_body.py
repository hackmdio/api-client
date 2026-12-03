from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="BatchRestoreTrashBody")


@_attrs_define
class BatchRestoreTrashBody:
    """
    Attributes:
        note_ids (list[str]):
    """

    note_ids: list[str]

    def to_dict(self) -> dict[str, Any]:
        note_ids = self.note_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "noteIds": note_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        note_ids = cast(list[str], d.pop("noteIds"))

        batch_restore_trash_body = cls(
            note_ids=note_ids,
        )

        return batch_restore_trash_body
