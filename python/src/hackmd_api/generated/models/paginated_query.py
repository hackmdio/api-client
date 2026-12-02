from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PaginatedQuery")


@_attrs_define
class PaginatedQuery:
    """
    Attributes:
        limit (float):
        page (float):
    """

    limit: float
    page: float

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        page = self.page

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "limit": limit,
                "page": page,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit")

        page = d.pop("page")

        paginated_query = cls(
            limit=limit,
            page=page,
        )

        return paginated_query
