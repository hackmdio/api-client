from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiValidationFieldError")


@_attrs_define
class ApiValidationFieldError:
    """
    Attributes:
        message (str):
        value (Any | Unset):
    """

    message: str
    value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        value = d.pop("value", UNSET)

        api_validation_field_error = cls(
            message=message,
            value=value,
        )

        return api_validation_field_error
