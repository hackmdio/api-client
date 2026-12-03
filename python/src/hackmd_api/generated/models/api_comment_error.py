from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApiCommentError")


@_attrs_define
class ApiCommentError:
    """
    Attributes:
        error_code (str):
        message (str):
    """

    error_code: str
    message: str

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "errorCode": error_code,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = d.pop("errorCode")

        message = d.pop("message")

        api_comment_error = cls(
            error_code=error_code,
            message=message,
        )

        return api_comment_error
