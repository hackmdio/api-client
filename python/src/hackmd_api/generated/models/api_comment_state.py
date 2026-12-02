from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.api_comment_state_reason_type_1 import ApiCommentStateReasonType1
from ..models.api_comment_state_reason_type_2_type_1 import ApiCommentStateReasonType2Type1
from ..models.api_comment_state_reason_type_3_type_1 import ApiCommentStateReasonType3Type1
from ..models.api_comment_status import ApiCommentStatus

if TYPE_CHECKING:
    from ..models.api_comment_state_deleted_user_actor import ApiCommentStateDeletedUserActor
    from ..models.api_comment_state_user_actor import ApiCommentStateUserActor


T = TypeVar("T", bound="ApiCommentState")


@_attrs_define
class ApiCommentState:
    """
    Attributes:
        status (ApiCommentStatus):
        reason (ApiCommentStateReasonType1 | ApiCommentStateReasonType2Type1 | ApiCommentStateReasonType3Type1 | None):
        acted_by (ApiCommentStateDeletedUserActor | ApiCommentStateUserActor | None):
        acted_at (float | None): Unix timestamp in milliseconds.
    """

    status: ApiCommentStatus
    reason: (
        ApiCommentStateReasonType1
        | ApiCommentStateReasonType2Type1
        | ApiCommentStateReasonType3Type1
        | None
    )
    acted_by: ApiCommentStateDeletedUserActor | ApiCommentStateUserActor | None
    acted_at: float | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_comment_state_deleted_user_actor import ApiCommentStateDeletedUserActor  # noqa: PLC0415
        from ..models.api_comment_state_user_actor import ApiCommentStateUserActor  # noqa: PLC0415

        status = self.status.value

        reason: None | str
        if isinstance(self.reason, ApiCommentStateReasonType1):
            reason = self.reason.value
        elif isinstance(self.reason, ApiCommentStateReasonType2Type1):
            reason = self.reason.value
        elif isinstance(self.reason, ApiCommentStateReasonType3Type1):
            reason = self.reason.value
        else:
            reason = self.reason

        acted_by: dict[str, Any] | None
        if isinstance(self.acted_by, ApiCommentStateUserActor):
            acted_by = self.acted_by.to_dict()
        elif isinstance(self.acted_by, ApiCommentStateDeletedUserActor):
            acted_by = self.acted_by.to_dict()
        else:
            acted_by = self.acted_by

        acted_at: float | None
        acted_at = self.acted_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "reason": reason,
                "actedBy": acted_by,
                "actedAt": acted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_comment_state_deleted_user_actor import ApiCommentStateDeletedUserActor  # noqa: PLC0415
        from ..models.api_comment_state_user_actor import ApiCommentStateUserActor  # noqa: PLC0415

        d = dict(src_dict)
        status = ApiCommentStatus(d.pop("status"))

        def _parse_reason(
            data: object,
        ) -> (
            ApiCommentStateReasonType1
            | ApiCommentStateReasonType2Type1
            | ApiCommentStateReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_api_comment_state_reason_type_1 = ApiCommentStateReasonType1(data)

                return componentsschemas_api_comment_state_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_api_comment_state_reason_type_2_type_1 = (
                    ApiCommentStateReasonType2Type1(data)
                )

                return componentsschemas_api_comment_state_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_api_comment_state_reason_type_3_type_1 = (
                    ApiCommentStateReasonType3Type1(data)
                )

                return componentsschemas_api_comment_state_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ApiCommentStateReasonType1
                | ApiCommentStateReasonType2Type1
                | ApiCommentStateReasonType3Type1
                | None,
                data,
            )

        reason = _parse_reason(d.pop("reason"))

        def _parse_acted_by(
            data: object,
        ) -> ApiCommentStateDeletedUserActor | ApiCommentStateUserActor | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_state_actor_type_0 = (
                    ApiCommentStateUserActor.from_dict(data)
                )

                return componentsschemas_api_comment_state_actor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_state_actor_type_1 = (
                    ApiCommentStateDeletedUserActor.from_dict(data)
                )

                return componentsschemas_api_comment_state_actor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiCommentStateDeletedUserActor | ApiCommentStateUserActor | None, data)

        acted_by = _parse_acted_by(d.pop("actedBy"))

        def _parse_acted_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        acted_at = _parse_acted_at(d.pop("actedAt"))

        api_comment_state = cls(
            status=status,
            reason=reason,
            acted_by=acted_by,
            acted_at=acted_at,
        )

        return api_comment_state
