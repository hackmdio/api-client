from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_comment_detail_reply import ApiCommentDetailReply
    from ..models.api_comment_head import ApiCommentHead
    from ..models.api_comment_resolution_cascade import ApiCommentResolutionCascade


T = TypeVar("T", bound="ApiCommentResolutionResponse")


@_attrs_define
class ApiCommentResolutionResponse:
    """
    Attributes:
        comment (ApiCommentDetailReply | ApiCommentHead):
        cascade (ApiCommentResolutionCascade | None):
    """

    comment: ApiCommentDetailReply | ApiCommentHead
    cascade: ApiCommentResolutionCascade | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_comment_head import ApiCommentHead  # noqa: PLC0415
        from ..models.api_comment_resolution_cascade import ApiCommentResolutionCascade  # noqa: PLC0415

        comment: dict[str, Any]
        if isinstance(self.comment, ApiCommentHead):
            comment = self.comment.to_dict()
        else:
            comment = self.comment.to_dict()

        cascade: dict[str, Any] | None
        if isinstance(self.cascade, ApiCommentResolutionCascade):
            cascade = self.cascade.to_dict()
        else:
            cascade = self.cascade

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "comment": comment,
                "cascade": cascade,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_comment_detail_reply import ApiCommentDetailReply  # noqa: PLC0415
        from ..models.api_comment_head import ApiCommentHead  # noqa: PLC0415
        from ..models.api_comment_resolution_cascade import ApiCommentResolutionCascade  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_comment(data: object) -> ApiCommentDetailReply | ApiCommentHead:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_detail_type_0 = ApiCommentHead.from_dict(data)

                return componentsschemas_api_comment_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_api_comment_detail_type_1 = ApiCommentDetailReply.from_dict(data)

            return componentsschemas_api_comment_detail_type_1

        comment = _parse_comment(d.pop("comment"))

        def _parse_cascade(data: object) -> ApiCommentResolutionCascade | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cascade_type_1 = ApiCommentResolutionCascade.from_dict(data)

                return cascade_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiCommentResolutionCascade | None, data)

        cascade = _parse_cascade(d.pop("cascade"))

        api_comment_resolution_response = cls(
            comment=comment,
            cascade=cascade,
        )

        return api_comment_resolution_response
