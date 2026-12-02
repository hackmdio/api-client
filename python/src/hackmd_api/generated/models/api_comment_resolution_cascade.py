from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApiCommentResolutionCascade")


@_attrs_define
class ApiCommentResolutionCascade:
    """
    Attributes:
        thread_id (UUID):
    """

    thread_id: UUID

    def to_dict(self) -> dict[str, Any]:
        thread_id = str(self.thread_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "threadId": thread_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        thread_id = UUID(d.pop("threadId"))

        api_comment_resolution_cascade = cls(
            thread_id=thread_id,
        )

        return api_comment_resolution_cascade
