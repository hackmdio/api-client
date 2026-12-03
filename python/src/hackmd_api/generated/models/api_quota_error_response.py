from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_quota_error_response_error import ApiQuotaErrorResponseError


T = TypeVar("T", bound="ApiQuotaErrorResponse")


@_attrs_define
class ApiQuotaErrorResponse:
    """
    Attributes:
        error (ApiQuotaErrorResponseError):
    """

    error: ApiQuotaErrorResponseError

    def to_dict(self) -> dict[str, Any]:
        error = self.error.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_quota_error_response_error import ApiQuotaErrorResponseError  # noqa: PLC0415

        d = dict(src_dict)
        error = ApiQuotaErrorResponseError.from_dict(d.pop("error"))

        api_quota_error_response = cls(
            error=error,
        )

        return api_quota_error_response
