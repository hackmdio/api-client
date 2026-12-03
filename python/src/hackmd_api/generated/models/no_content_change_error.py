from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.no_content_change_error_error_code import NoContentChangeErrorErrorCode
from ..models.no_content_change_error_latest_name_source import NoContentChangeErrorLatestNameSource

T = TypeVar("T", bound="NoContentChangeError")


@_attrs_define
class NoContentChangeError:
    """
    Attributes:
        error_code (NoContentChangeErrorErrorCode):
        message (str):
        latest_version_id (str):
        latest_name_source (NoContentChangeErrorLatestNameSource):
    """

    error_code: NoContentChangeErrorErrorCode
    message: str
    latest_version_id: str
    latest_name_source: NoContentChangeErrorLatestNameSource

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code.value

        message = self.message

        latest_version_id = self.latest_version_id

        latest_name_source = self.latest_name_source.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error_code": error_code,
                "message": message,
                "latest_version_id": latest_version_id,
                "latest_name_source": latest_name_source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = NoContentChangeErrorErrorCode(d.pop("error_code"))

        message = d.pop("message")

        latest_version_id = d.pop("latest_version_id")

        latest_name_source = NoContentChangeErrorLatestNameSource(d.pop("latest_name_source"))

        no_content_change_error = cls(
            error_code=error_code,
            message=message,
            latest_version_id=latest_version_id,
            latest_name_source=latest_name_source,
        )

        return no_content_change_error
