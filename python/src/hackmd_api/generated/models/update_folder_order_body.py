from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_folder_order import ApiFolderOrder


T = TypeVar("T", bound="UpdateFolderOrderBody")


@_attrs_define
class UpdateFolderOrderBody:
    """
    Attributes:
        order (ApiFolderOrder): Per-user display order of folders: maps each parent folder id (or `root`) to
            an ordered list of child folder ids. Keys and values use the same UUIDs as
            {@link ApiFolder.id} (not Yjs clientIds stored internally in preferences).
    """

    order: ApiFolderOrder

    def to_dict(self) -> dict[str, Any]:
        order = self.order.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "order": order,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_folder_order import ApiFolderOrder  # noqa: PLC0415

        d = dict(src_dict)
        order = ApiFolderOrder.from_dict(d.pop("order"))

        update_folder_order_body = cls(
            order=order,
        )

        return update_folder_order_body
