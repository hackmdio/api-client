from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.api_webhook_configured_status import ApiWebhookConfiguredStatus
from ..models.api_webhook_configured_status_reason_type_1 import (
    ApiWebhookConfiguredStatusReasonType1,
)
from ..models.api_webhook_configured_status_reason_type_2_type_1 import (
    ApiWebhookConfiguredStatusReasonType2Type1,
)
from ..models.api_webhook_configured_status_reason_type_3_type_1 import (
    ApiWebhookConfiguredStatusReasonType3Type1,
)
from ..models.api_webhook_delivery_policy_reason_type_1 import ApiWebhookDeliveryPolicyReasonType1
from ..models.api_webhook_delivery_policy_reason_type_2_type_1 import (
    ApiWebhookDeliveryPolicyReasonType2Type1,
)
from ..models.api_webhook_delivery_policy_reason_type_3_type_1 import (
    ApiWebhookDeliveryPolicyReasonType3Type1,
)
from ..models.api_webhook_delivery_policy_status import ApiWebhookDeliveryPolicyStatus
from ..models.api_webhook_event_delivery_mode import ApiWebhookEventDeliveryMode

if TYPE_CHECKING:
    from ..models.api_webhook_scope_type_0 import ApiWebhookScopeType0
    from ..models.api_webhook_scope_type_1 import ApiWebhookScopeType1


T = TypeVar("T", bound="CreateTeamWebhookResponse201")


@_attrs_define
class CreateTeamWebhookResponse201:
    """
    Attributes:
        updated_at (float):
        created_at (float):
        event_delivery_mode (ApiWebhookEventDeliveryMode):
        delivery_policy_reason (ApiWebhookDeliveryPolicyReasonType1 | ApiWebhookDeliveryPolicyReasonType2Type1 |
            ApiWebhookDeliveryPolicyReasonType3Type1 | None):
        delivery_policy_status (ApiWebhookDeliveryPolicyStatus):
        configured_status_reason (ApiWebhookConfiguredStatusReasonType1 | ApiWebhookConfiguredStatusReasonType2Type1 |
            ApiWebhookConfiguredStatusReasonType3Type1 | None):
        configured_status (ApiWebhookConfiguredStatus):
        scope (ApiWebhookScopeType0 | ApiWebhookScopeType1):
        url (str):
        name (str):
        id (str):
        secret (str):
    """

    updated_at: float
    created_at: float
    event_delivery_mode: ApiWebhookEventDeliveryMode
    delivery_policy_reason: (
        ApiWebhookDeliveryPolicyReasonType1
        | ApiWebhookDeliveryPolicyReasonType2Type1
        | ApiWebhookDeliveryPolicyReasonType3Type1
        | None
    )
    delivery_policy_status: ApiWebhookDeliveryPolicyStatus
    configured_status_reason: (
        ApiWebhookConfiguredStatusReasonType1
        | ApiWebhookConfiguredStatusReasonType2Type1
        | ApiWebhookConfiguredStatusReasonType3Type1
        | None
    )
    configured_status: ApiWebhookConfiguredStatus
    scope: ApiWebhookScopeType0 | ApiWebhookScopeType1
    url: str
    name: str
    id: str
    secret: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_webhook_scope_type_0 import ApiWebhookScopeType0  # noqa: PLC0415

        updated_at = self.updated_at

        created_at = self.created_at

        event_delivery_mode = self.event_delivery_mode.value

        delivery_policy_reason: None | str
        if isinstance(self.delivery_policy_reason, ApiWebhookDeliveryPolicyReasonType1):
            delivery_policy_reason = self.delivery_policy_reason.value
        elif isinstance(self.delivery_policy_reason, ApiWebhookDeliveryPolicyReasonType2Type1):
            delivery_policy_reason = self.delivery_policy_reason.value
        elif isinstance(self.delivery_policy_reason, ApiWebhookDeliveryPolicyReasonType3Type1):
            delivery_policy_reason = self.delivery_policy_reason.value
        else:
            delivery_policy_reason = self.delivery_policy_reason

        delivery_policy_status = self.delivery_policy_status.value

        configured_status_reason: None | str
        if isinstance(self.configured_status_reason, ApiWebhookConfiguredStatusReasonType1):
            configured_status_reason = self.configured_status_reason.value
        elif isinstance(self.configured_status_reason, ApiWebhookConfiguredStatusReasonType2Type1):
            configured_status_reason = self.configured_status_reason.value
        elif isinstance(self.configured_status_reason, ApiWebhookConfiguredStatusReasonType3Type1):
            configured_status_reason = self.configured_status_reason.value
        else:
            configured_status_reason = self.configured_status_reason

        configured_status = self.configured_status.value

        scope: dict[str, Any]
        if isinstance(self.scope, ApiWebhookScopeType0):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        url = self.url

        name = self.name

        id = self.id

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "updatedAt": updated_at,
                "createdAt": created_at,
                "eventDeliveryMode": event_delivery_mode,
                "deliveryPolicyReason": delivery_policy_reason,
                "deliveryPolicyStatus": delivery_policy_status,
                "configuredStatusReason": configured_status_reason,
                "configuredStatus": configured_status,
                "scope": scope,
                "url": url,
                "name": name,
                "id": id,
                "secret": secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_webhook_scope_type_0 import ApiWebhookScopeType0  # noqa: PLC0415
        from ..models.api_webhook_scope_type_1 import ApiWebhookScopeType1  # noqa: PLC0415

        d = dict(src_dict)
        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        event_delivery_mode = ApiWebhookEventDeliveryMode(d.pop("eventDeliveryMode"))

        def _parse_delivery_policy_reason(
            data: object,
        ) -> (
            ApiWebhookDeliveryPolicyReasonType1
            | ApiWebhookDeliveryPolicyReasonType2Type1
            | ApiWebhookDeliveryPolicyReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_policy_reason_type_1 = ApiWebhookDeliveryPolicyReasonType1(data)

                return delivery_policy_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_policy_reason_type_2_type_1 = ApiWebhookDeliveryPolicyReasonType2Type1(
                    data
                )

                return delivery_policy_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivery_policy_reason_type_3_type_1 = ApiWebhookDeliveryPolicyReasonType3Type1(
                    data
                )

                return delivery_policy_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ApiWebhookDeliveryPolicyReasonType1
                | ApiWebhookDeliveryPolicyReasonType2Type1
                | ApiWebhookDeliveryPolicyReasonType3Type1
                | None,
                data,
            )

        delivery_policy_reason = _parse_delivery_policy_reason(d.pop("deliveryPolicyReason"))

        delivery_policy_status = ApiWebhookDeliveryPolicyStatus(d.pop("deliveryPolicyStatus"))

        def _parse_configured_status_reason(
            data: object,
        ) -> (
            ApiWebhookConfiguredStatusReasonType1
            | ApiWebhookConfiguredStatusReasonType2Type1
            | ApiWebhookConfiguredStatusReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                configured_status_reason_type_1 = ApiWebhookConfiguredStatusReasonType1(data)

                return configured_status_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                configured_status_reason_type_2_type_1 = ApiWebhookConfiguredStatusReasonType2Type1(
                    data
                )

                return configured_status_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                configured_status_reason_type_3_type_1 = ApiWebhookConfiguredStatusReasonType3Type1(
                    data
                )

                return configured_status_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ApiWebhookConfiguredStatusReasonType1
                | ApiWebhookConfiguredStatusReasonType2Type1
                | ApiWebhookConfiguredStatusReasonType3Type1
                | None,
                data,
            )

        configured_status_reason = _parse_configured_status_reason(d.pop("configuredStatusReason"))

        configured_status = ApiWebhookConfiguredStatus(d.pop("configuredStatus"))

        def _parse_scope(data: object) -> ApiWebhookScopeType0 | ApiWebhookScopeType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_webhook_scope_type_0 = ApiWebhookScopeType0.from_dict(data)

                return componentsschemas_api_webhook_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_api_webhook_scope_type_1 = ApiWebhookScopeType1.from_dict(data)

            return componentsschemas_api_webhook_scope_type_1

        scope = _parse_scope(d.pop("scope"))

        url = d.pop("url")

        name = d.pop("name")

        id = d.pop("id")

        secret = d.pop("secret")

        create_team_webhook_response_201 = cls(
            updated_at=updated_at,
            created_at=created_at,
            event_delivery_mode=event_delivery_mode,
            delivery_policy_reason=delivery_policy_reason,
            delivery_policy_status=delivery_policy_status,
            configured_status_reason=configured_status_reason,
            configured_status=configured_status,
            scope=scope,
            url=url,
            name=name,
            id=id,
            secret=secret,
        )

        create_team_webhook_response_201.additional_properties = d
        return create_team_webhook_response_201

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
