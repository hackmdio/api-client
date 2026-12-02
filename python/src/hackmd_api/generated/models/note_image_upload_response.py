from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.note_image_upload_response_data import NoteImageUploadResponseData


T = TypeVar("T", bound="NoteImageUploadResponse")


@_attrs_define
class NoteImageUploadResponse:
    """
    Attributes:
        data (NoteImageUploadResponseData):
    """

    data: NoteImageUploadResponseData

    def to_dict(self) -> dict[str, Any]:
        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.note_image_upload_response_data import NoteImageUploadResponseData  # noqa: PLC0415

        d = dict(src_dict)
        data = NoteImageUploadResponseData.from_dict(d.pop("data"))

        note_image_upload_response = cls(
            data=data,
        )

        return note_image_upload_response
