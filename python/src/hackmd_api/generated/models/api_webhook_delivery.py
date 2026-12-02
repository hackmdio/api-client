from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.api_webhook_delivery_attempt_kind import ApiWebhookDeliveryAttemptKind
from ..models.api_webhook_delivery_status import ApiWebhookDeliveryStatus
from ..models.webhook_delivery_status_category import WebhookDeliveryStatusCategory

T = TypeVar("T", bound="ApiWebhookDelivery")


@_attrs_define
class ApiWebhookDelivery:
    """
    Attributes:
        delivered_at (float | None):
        created_at (float):
        latency_ms (float | None):
        error_message (None | str):
        error_category (None | str):
        http_status (float | None):
        status_category (WebhookDeliveryStatusCategory):
        status (ApiWebhookDeliveryStatus):
        attempt_kind (ApiWebhookDeliveryAttemptKind):
        event_type (str):
        id (str):
    """

    delivered_at: float | None
    created_at: float
    latency_ms: float | None
    error_message: None | str
    error_category: None | str
    http_status: float | None
    status_category: WebhookDeliveryStatusCategory
    status: ApiWebhookDeliveryStatus
    attempt_kind: ApiWebhookDeliveryAttemptKind
    event_type: str
    id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivered_at: float | None
        delivered_at = self.delivered_at

        created_at = self.created_at

        latency_ms: float | None
        latency_ms = self.latency_ms

        error_message: None | str
        error_message = self.error_message

        error_category: None | str
        error_category = self.error_category

        http_status: float | None
        http_status = self.http_status

        status_category = self.status_category.value

        status = self.status.value

        attempt_kind = self.attempt_kind.value

        event_type = self.event_type

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deliveredAt": delivered_at,
                "createdAt": created_at,
                "latencyMs": latency_ms,
                "errorMessage": error_message,
                "errorCategory": error_category,
                "httpStatus": http_status,
                "statusCategory": status_category,
                "status": status,
                "attemptKind": attempt_kind,
                "eventType": event_type,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_delivered_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt"))

        created_at = d.pop("createdAt")

        def _parse_latency_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        latency_ms = _parse_latency_ms(d.pop("latencyMs"))

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("errorMessage"))

        def _parse_error_category(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_category = _parse_error_category(d.pop("errorCategory"))

        def _parse_http_status(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        http_status = _parse_http_status(d.pop("httpStatus"))

        status_category = WebhookDeliveryStatusCategory(d.pop("statusCategory"))

        status = ApiWebhookDeliveryStatus(d.pop("status"))

        attempt_kind = ApiWebhookDeliveryAttemptKind(d.pop("attemptKind"))

        event_type = d.pop("eventType")

        id = d.pop("id")

        api_webhook_delivery = cls(
            delivered_at=delivered_at,
            created_at=created_at,
            latency_ms=latency_ms,
            error_message=error_message,
            error_category=error_category,
            http_status=http_status,
            status_category=status_category,
            status=status,
            attempt_kind=attempt_kind,
            event_type=event_type,
            id=id,
        )

        api_webhook_delivery.additional_properties = d
        return api_webhook_delivery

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
