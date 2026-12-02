from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_webhook_data_scope_type_1_type import CreateWebhookDataScopeType1Type

T = TypeVar("T", bound="CreateWebhookDataScopeType1")


@_attrs_define
class CreateWebhookDataScopeType1:
    """
    Attributes:
        folder_id (str):
        type_ (CreateWebhookDataScopeType1Type):
    """

    folder_id: str
    type_: CreateWebhookDataScopeType1Type
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folder_id = self.folder_id

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "folderId": folder_id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        folder_id = d.pop("folderId")

        type_ = CreateWebhookDataScopeType1Type(d.pop("type"))

        create_webhook_data_scope_type_1 = cls(
            folder_id=folder_id,
            type_=type_,
        )

        create_webhook_data_scope_type_1.additional_properties = d
        return create_webhook_data_scope_type_1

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
