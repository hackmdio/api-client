from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaginatedResponseApiWebhookDeliveryMeta")


@_attrs_define
class PaginatedResponseApiWebhookDeliveryMeta:
    """
    Attributes:
        limit (float):
        page (float):
        total_pages (float | Unset):
        total (float | Unset):
    """

    limit: float
    page: float
    total_pages: float | Unset = UNSET
    total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        page = self.page

        total_pages = self.total_pages

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limit": limit,
                "page": page,
            }
        )
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit")

        page = d.pop("page")

        total_pages = d.pop("totalPages", UNSET)

        total = d.pop("total", UNSET)

        paginated_response_api_webhook_delivery_meta = cls(
            limit=limit,
            page=page,
            total_pages=total_pages,
            total=total,
        )

        paginated_response_api_webhook_delivery_meta.additional_properties = d
        return paginated_response_api_webhook_delivery_meta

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
