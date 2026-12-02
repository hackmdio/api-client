from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApiCommentPagination")


@_attrs_define
class ApiCommentPagination:
    """
    Attributes:
        page (int):
        limit (int):
        has_next (bool):
    """

    page: int
    limit: int
    has_next: bool

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        limit = self.limit

        has_next = self.has_next

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "page": page,
                "limit": limit,
                "hasNext": has_next,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        page = d.pop("page")

        limit = d.pop("limit")

        has_next = d.pop("hasNext")

        api_comment_pagination = cls(
            page=page,
            limit=limit,
            has_next=has_next,
        )

        return api_comment_pagination
