from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_webhook_data_scope_type_0 import CreateWebhookDataScopeType0
    from ..models.create_webhook_data_scope_type_1 import CreateWebhookDataScopeType1


T = TypeVar("T", bound="CreateApiWebhookBody")


@_attrs_define
class CreateApiWebhookBody:
    """
    Attributes:
        scope (CreateWebhookDataScopeType0 | CreateWebhookDataScopeType1):
        url (str):
        name (None | str | Unset):
        active (bool | Unset):
    """

    scope: CreateWebhookDataScopeType0 | CreateWebhookDataScopeType1
    url: str
    name: None | str | Unset = UNSET
    active: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_webhook_data_scope_type_0 import CreateWebhookDataScopeType0  # noqa: PLC0415

        scope: dict[str, Any]
        if isinstance(self.scope, CreateWebhookDataScopeType0):
            scope = self.scope.to_dict()
        else:
            scope = self.scope.to_dict()

        url = self.url

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        active = self.active

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "url": url,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if active is not UNSET:
            field_dict["active"] = active

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_webhook_data_scope_type_0 import CreateWebhookDataScopeType0  # noqa: PLC0415
        from ..models.create_webhook_data_scope_type_1 import CreateWebhookDataScopeType1  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_scope(data: object) -> CreateWebhookDataScopeType0 | CreateWebhookDataScopeType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scope_type_0 = CreateWebhookDataScopeType0.from_dict(data)

                return scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            scope_type_1 = CreateWebhookDataScopeType1.from_dict(data)

            return scope_type_1

        scope = _parse_scope(d.pop("scope"))

        url = d.pop("url")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        active = d.pop("active", UNSET)

        create_api_webhook_body = cls(
            scope=scope,
            url=url,
            name=name,
            active=active,
        )

        create_api_webhook_body.additional_properties = d
        return create_api_webhook_body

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
