from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.api_comment_reaction_shortcode import ApiCommentReactionShortcode

T = TypeVar("T", bound="ApiCommentReactionSummary")


@_attrs_define
class ApiCommentReactionSummary:
    """
    Attributes:
        shortcode (ApiCommentReactionShortcode):
        count (int):
    """

    shortcode: ApiCommentReactionShortcode
    count: int

    def to_dict(self) -> dict[str, Any]:
        shortcode = self.shortcode.value

        count = self.count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shortcode": shortcode,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shortcode = ApiCommentReactionShortcode(d.pop("shortcode"))

        count = d.pop("count")

        api_comment_reaction_summary = cls(
            shortcode=shortcode,
            count=count,
        )

        return api_comment_reaction_summary
