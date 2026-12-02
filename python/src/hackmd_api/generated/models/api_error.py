from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiError")


@_attrs_define
class ApiError:
    """
    Attributes:
        error_code (str):
        message (str):
        unavailable_ref (str | Unset):
    """

    error_code: str
    message: str
    unavailable_ref: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code

        message = self.message

        unavailable_ref = self.unavailable_ref

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error_code": error_code,
                "message": message,
            }
        )
        if unavailable_ref is not UNSET:
            field_dict["unavailable_ref"] = unavailable_ref

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = d.pop("error_code")

        message = d.pop("message")

        unavailable_ref = d.pop("unavailable_ref", UNSET)

        api_error = cls(
            error_code=error_code,
            message=message,
            unavailable_ref=unavailable_ref,
        )

        return api_error
