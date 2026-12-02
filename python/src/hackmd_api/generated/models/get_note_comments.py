from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_comment_head import ApiCommentHead
    from ..models.api_comment_list_reply import ApiCommentListReply
    from ..models.api_comment_pagination import ApiCommentPagination


T = TypeVar("T", bound="GetNoteComments")


@_attrs_define
class GetNoteComments:
    """
    Attributes:
        comments (list[ApiCommentHead | ApiCommentListReply]):
        pagination (ApiCommentPagination):
    """

    comments: list[ApiCommentHead | ApiCommentListReply]
    pagination: ApiCommentPagination

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_comment_head import ApiCommentHead  # noqa: PLC0415

        comments = []
        for comments_item_data in self.comments:
            comments_item: dict[str, Any]
            if isinstance(comments_item_data, ApiCommentHead):
                comments_item = comments_item_data.to_dict()
            else:
                comments_item = comments_item_data.to_dict()

            comments.append(comments_item)

        pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "comments": comments,
                "pagination": pagination,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_comment_head import ApiCommentHead  # noqa: PLC0415
        from ..models.api_comment_list_reply import ApiCommentListReply  # noqa: PLC0415
        from ..models.api_comment_pagination import ApiCommentPagination  # noqa: PLC0415

        d = dict(src_dict)
        comments = []
        _comments = d.pop("comments")
        for comments_item_data in _comments:

            def _parse_comments_item(data: object) -> ApiCommentHead | ApiCommentListReply:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_api_comment_type_0 = ApiCommentHead.from_dict(data)

                    return componentsschemas_api_comment_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_type_1 = ApiCommentListReply.from_dict(data)

                return componentsschemas_api_comment_type_1

            comments_item = _parse_comments_item(comments_item_data)

            comments.append(comments_item)

        pagination = ApiCommentPagination.from_dict(d.pop("pagination"))

        get_note_comments = cls(
            comments=comments,
            pagination=pagination,
        )

        return get_note_comments
