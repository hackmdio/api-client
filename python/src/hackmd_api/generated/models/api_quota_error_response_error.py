from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.api_quota_error_response_error_code import ApiQuotaErrorResponseErrorCode

T = TypeVar("T", bound="ApiQuotaErrorResponseError")


@_attrs_define
class ApiQuotaErrorResponseError:
    """
    Attributes:
        upgrade_url (str):
        help_url (str):
        message (str):
        code (ApiQuotaErrorResponseErrorCode):
    """

    upgrade_url: str
    help_url: str
    message: str
    code: ApiQuotaErrorResponseErrorCode
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        upgrade_url = self.upgrade_url

        help_url = self.help_url

        message = self.message

        code = self.code.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "upgradeUrl": upgrade_url,
                "helpUrl": help_url,
                "message": message,
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upgrade_url = d.pop("upgradeUrl")

        help_url = d.pop("helpUrl")

        message = d.pop("message")

        code = ApiQuotaErrorResponseErrorCode(d.pop("code"))

        api_quota_error_response_error = cls(
            upgrade_url=upgrade_url,
            help_url=help_url,
            message=message,
            code=code,
        )

        api_quota_error_response_error.additional_properties = d
        return api_quota_error_response_error

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
