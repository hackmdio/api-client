from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_comment_head_content_type import ApiCommentHeadContentType

if TYPE_CHECKING:
    from ..models.api_comment_anchor import ApiCommentAnchor
    from ..models.api_comment_deleted_user_actor import ApiCommentDeletedUserActor
    from ..models.api_comment_guest_actor import ApiCommentGuestActor
    from ..models.api_comment_reaction_summary import ApiCommentReactionSummary
    from ..models.api_comment_state import ApiCommentState
    from ..models.api_comment_team_actor import ApiCommentTeamActor
    from ..models.api_comment_thread_state import ApiCommentThreadState
    from ..models.api_comment_user_actor import ApiCommentUserActor


T = TypeVar("T", bound="ApiCommentHead")


@_attrs_define
class ApiCommentHead:
    """
    Attributes:
        id (UUID):
        thread_id (UUID):
        actor (ApiCommentDeletedUserActor | ApiCommentGuestActor | ApiCommentTeamActor | ApiCommentUserActor):
        body (str):
        content_type (ApiCommentHeadContentType):
        comment_state (ApiCommentState):
        is_pinned (bool):
        anchor (ApiCommentAnchor | None):
        current_anchor (ApiCommentAnchor | None):
        excerpt (None | str):
        reactions (list[ApiCommentReactionSummary]):
        created_at (float): Unix timestamp in milliseconds.
        updated_at (float): Unix timestamp in milliseconds.
        is_thread_head (bool):
        reply_count (int):
        thread_state (ApiCommentThreadState):
    """

    id: UUID
    thread_id: UUID
    actor: (
        ApiCommentDeletedUserActor
        | ApiCommentGuestActor
        | ApiCommentTeamActor
        | ApiCommentUserActor
    )
    body: str
    content_type: ApiCommentHeadContentType
    comment_state: ApiCommentState
    is_pinned: bool
    anchor: ApiCommentAnchor | None
    current_anchor: ApiCommentAnchor | None
    excerpt: None | str
    reactions: list[ApiCommentReactionSummary]
    created_at: float
    updated_at: float
    is_thread_head: bool
    reply_count: int
    thread_state: ApiCommentThreadState

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_comment_anchor import ApiCommentAnchor  # noqa: PLC0415
        from ..models.api_comment_guest_actor import ApiCommentGuestActor  # noqa: PLC0415
        from ..models.api_comment_team_actor import ApiCommentTeamActor  # noqa: PLC0415
        from ..models.api_comment_user_actor import ApiCommentUserActor  # noqa: PLC0415

        id = str(self.id)

        thread_id = str(self.thread_id)

        actor: dict[str, Any]
        if isinstance(self.actor, ApiCommentUserActor):
            actor = self.actor.to_dict()
        elif isinstance(self.actor, ApiCommentGuestActor):
            actor = self.actor.to_dict()
        elif isinstance(self.actor, ApiCommentTeamActor):
            actor = self.actor.to_dict()
        else:
            actor = self.actor.to_dict()

        body = self.body

        content_type = self.content_type.value

        comment_state = self.comment_state.to_dict()

        is_pinned = self.is_pinned

        anchor: dict[str, Any] | None
        if isinstance(self.anchor, ApiCommentAnchor):
            anchor = self.anchor.to_dict()
        else:
            anchor = self.anchor

        current_anchor: dict[str, Any] | None
        if isinstance(self.current_anchor, ApiCommentAnchor):
            current_anchor = self.current_anchor.to_dict()
        else:
            current_anchor = self.current_anchor

        excerpt: None | str
        excerpt = self.excerpt

        reactions = []
        for reactions_item_data in self.reactions:
            reactions_item = reactions_item_data.to_dict()
            reactions.append(reactions_item)

        created_at = self.created_at

        updated_at = self.updated_at

        is_thread_head = self.is_thread_head

        reply_count = self.reply_count

        thread_state = self.thread_state.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "threadId": thread_id,
                "actor": actor,
                "body": body,
                "contentType": content_type,
                "commentState": comment_state,
                "isPinned": is_pinned,
                "anchor": anchor,
                "currentAnchor": current_anchor,
                "excerpt": excerpt,
                "reactions": reactions,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "isThreadHead": is_thread_head,
                "replyCount": reply_count,
                "threadState": thread_state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_comment_anchor import ApiCommentAnchor  # noqa: PLC0415
        from ..models.api_comment_deleted_user_actor import ApiCommentDeletedUserActor  # noqa: PLC0415
        from ..models.api_comment_guest_actor import ApiCommentGuestActor  # noqa: PLC0415
        from ..models.api_comment_reaction_summary import ApiCommentReactionSummary  # noqa: PLC0415
        from ..models.api_comment_state import ApiCommentState  # noqa: PLC0415
        from ..models.api_comment_team_actor import ApiCommentTeamActor  # noqa: PLC0415
        from ..models.api_comment_thread_state import ApiCommentThreadState  # noqa: PLC0415
        from ..models.api_comment_user_actor import ApiCommentUserActor  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        thread_id = UUID(d.pop("threadId"))

        def _parse_actor(
            data: object,
        ) -> (
            ApiCommentDeletedUserActor
            | ApiCommentGuestActor
            | ApiCommentTeamActor
            | ApiCommentUserActor
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_actor_type_0 = ApiCommentUserActor.from_dict(data)

                return componentsschemas_api_comment_actor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_actor_type_1 = ApiCommentGuestActor.from_dict(data)

                return componentsschemas_api_comment_actor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_comment_actor_type_2 = ApiCommentTeamActor.from_dict(data)

                return componentsschemas_api_comment_actor_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_api_comment_actor_type_3 = ApiCommentDeletedUserActor.from_dict(data)

            return componentsschemas_api_comment_actor_type_3

        actor = _parse_actor(d.pop("actor"))

        body = d.pop("body")

        content_type = ApiCommentHeadContentType(d.pop("contentType"))

        comment_state = ApiCommentState.from_dict(d.pop("commentState"))

        is_pinned = d.pop("isPinned")

        def _parse_anchor(data: object) -> ApiCommentAnchor | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                anchor_type_1 = ApiCommentAnchor.from_dict(data)

                return anchor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiCommentAnchor | None, data)

        anchor = _parse_anchor(d.pop("anchor"))

        def _parse_current_anchor(data: object) -> ApiCommentAnchor | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_anchor_type_1 = ApiCommentAnchor.from_dict(data)

                return current_anchor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiCommentAnchor | None, data)

        current_anchor = _parse_current_anchor(d.pop("currentAnchor"))

        def _parse_excerpt(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        excerpt = _parse_excerpt(d.pop("excerpt"))

        reactions = []
        _reactions = d.pop("reactions")
        for reactions_item_data in _reactions:
            reactions_item = ApiCommentReactionSummary.from_dict(reactions_item_data)

            reactions.append(reactions_item)

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        is_thread_head = d.pop("isThreadHead")

        reply_count = d.pop("replyCount")

        thread_state = ApiCommentThreadState.from_dict(d.pop("threadState"))

        api_comment_head = cls(
            id=id,
            thread_id=thread_id,
            actor=actor,
            body=body,
            content_type=content_type,
            comment_state=comment_state,
            is_pinned=is_pinned,
            anchor=anchor,
            current_anchor=current_anchor,
            excerpt=excerpt,
            reactions=reactions,
            created_at=created_at,
            updated_at=updated_at,
            is_thread_head=is_thread_head,
            reply_count=reply_count,
            thread_state=thread_state,
        )

        return api_comment_head
