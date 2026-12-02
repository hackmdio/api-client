from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.api_validation_error_message import ApiValidationErrorMessage

if TYPE_CHECKING:
    from ..models.record_string_api_validation_field_error import (
        RecordStringApiValidationFieldError,
    )


T = TypeVar("T", bound="ApiValidationError")


@_attrs_define
class ApiValidationError:
    """
    Attributes:
        message (ApiValidationErrorMessage):
        details (RecordStringApiValidationFieldError): Construct a type with a set of properties K of type T
    """

    message: ApiValidationErrorMessage
    details: RecordStringApiValidationFieldError

    def to_dict(self) -> dict[str, Any]:
        message = self.message.value

        details = self.details.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "details": details,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_string_api_validation_field_error import (
            RecordStringApiValidationFieldError,  # noqa: PLC0415
        )

        d = dict(src_dict)
        message = ApiValidationErrorMessage(d.pop("message"))

        details = RecordStringApiValidationFieldError.from_dict(d.pop("details"))

        api_validation_error = cls(
            message=message,
            details=details,
        )

        return api_validation_error
