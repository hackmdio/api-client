from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.version_not_named_error_error_code import VersionNotNamedErrorErrorCode

T = TypeVar("T", bound="VersionNotNamedError")


@_attrs_define
class VersionNotNamedError:
    """
    Attributes:
        error_code (VersionNotNamedErrorErrorCode):
        message (str):
        version_id (str):
    """

    error_code: VersionNotNamedErrorErrorCode
    message: str
    version_id: str

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code.value

        message = self.message

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error_code": error_code,
                "message": message,
                "version_id": version_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = VersionNotNamedErrorErrorCode(d.pop("error_code"))

        message = d.pop("message")

        version_id = d.pop("version_id")

        version_not_named_error = cls(
            error_code=error_code,
            message=message,
            version_id=version_id,
        )

        return version_not_named_error
