from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.single_note import SingleNote


T = TypeVar("T", bound="CreateNoteMultiStatusResponse")


@_attrs_define
class CreateNoteMultiStatusResponse:
    """
    Attributes:
        note (SingleNote):
        error (str):
    """

    note: SingleNote
    error: str

    def to_dict(self) -> dict[str, Any]:
        note = self.note.to_dict()

        error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "note": note,
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.single_note import SingleNote  # noqa: PLC0415

        d = dict(src_dict)
        note = SingleNote.from_dict(d.pop("note"))

        error = d.pop("error")

        create_note_multi_status_response = cls(
            note=note,
            error=error,
        )

        return create_note_multi_status_response
