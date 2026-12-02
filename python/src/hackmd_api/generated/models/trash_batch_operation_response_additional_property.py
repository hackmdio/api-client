from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.batch_operation_error import BatchOperationError
from ..models.trash_batch_operation_response_additional_property_status import (
    TrashBatchOperationResponseAdditionalPropertyStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TrashBatchOperationResponseAdditionalProperty")


@_attrs_define
class TrashBatchOperationResponseAdditionalProperty:
    """
    Attributes:
        status (TrashBatchOperationResponseAdditionalPropertyStatus):
        reason (BatchOperationError | Unset):
    """

    status: TrashBatchOperationResponseAdditionalPropertyStatus
    reason: BatchOperationError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = TrashBatchOperationResponseAdditionalPropertyStatus(d.pop("status"))

        _reason = d.pop("reason", UNSET)
        reason: BatchOperationError | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = BatchOperationError(_reason)

        trash_batch_operation_response_additional_property = cls(
            status=status,
            reason=reason,
        )

        trash_batch_operation_response_additional_property.additional_properties = d
        return trash_batch_operation_response_additional_property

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
