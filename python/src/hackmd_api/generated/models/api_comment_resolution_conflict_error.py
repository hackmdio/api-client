from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.api_comment_state import ApiCommentState


T = TypeVar("T", bound="ApiCommentResolutionConflictError")


@_attrs_define
class ApiCommentResolutionConflictError:
    """
    Attributes:
        error_code (str):
        message (str):
        comment_state (ApiCommentState):
    """

    error_code: str
    message: str
    comment_state: ApiCommentState

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code

        message = self.message

        comment_state = self.comment_state.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "errorCode": error_code,
                "message": message,
                "commentState": comment_state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_comment_state import ApiCommentState  # noqa: PLC0415

        d = dict(src_dict)
        error_code = d.pop("errorCode")

        message = d.pop("message")

        comment_state = ApiCommentState.from_dict(d.pop("commentState"))

        api_comment_resolution_conflict_error = cls(
            error_code=error_code,
            message=message,
            comment_state=comment_state,
        )

        return api_comment_resolution_conflict_error
