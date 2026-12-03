from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_webhook_delivery import ApiWebhookDelivery
    from ..models.paginated_response_api_webhook_delivery_meta import (
        PaginatedResponseApiWebhookDeliveryMeta,
    )


T = TypeVar("T", bound="PaginatedResponseApiWebhookDelivery")


@_attrs_define
class PaginatedResponseApiWebhookDelivery:
    """
    Attributes:
        data (list[ApiWebhookDelivery]):
        meta (PaginatedResponseApiWebhookDeliveryMeta):
    """

    data: list[ApiWebhookDelivery]
    meta: PaginatedResponseApiWebhookDeliveryMeta

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        meta = self.meta.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "meta": meta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_webhook_delivery import ApiWebhookDelivery  # noqa: PLC0415
        from ..models.paginated_response_api_webhook_delivery_meta import (
            PaginatedResponseApiWebhookDeliveryMeta,  # noqa: PLC0415
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ApiWebhookDelivery.from_dict(data_item_data)

            data.append(data_item)

        meta = PaginatedResponseApiWebhookDeliveryMeta.from_dict(d.pop("meta"))

        paginated_response_api_webhook_delivery = cls(
            data=data,
            meta=meta,
        )

        return paginated_response_api_webhook_delivery
