from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.api_note_features_citation import ApiNoteFeaturesCitation
from ..models.api_note_features_emoji_reply import ApiNoteFeaturesEmojiReply
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiNoteFeatures")


@_attrs_define
class ApiNoteFeatures:
    """
    Attributes:
        emoji_reply (ApiNoteFeaturesEmojiReply | Unset):
        citation (ApiNoteFeaturesCitation | Unset):
    """

    emoji_reply: ApiNoteFeaturesEmojiReply | Unset = UNSET
    citation: ApiNoteFeaturesCitation | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        emoji_reply: str | Unset = UNSET
        if not isinstance(self.emoji_reply, Unset):
            emoji_reply = self.emoji_reply.value

        citation: str | Unset = UNSET
        if not isinstance(self.citation, Unset):
            citation = self.citation.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if emoji_reply is not UNSET:
            field_dict["emoji-reply"] = emoji_reply
        if citation is not UNSET:
            field_dict["citation"] = citation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _emoji_reply = d.pop("emoji-reply", UNSET)
        emoji_reply: ApiNoteFeaturesEmojiReply | Unset
        if isinstance(_emoji_reply, Unset):
            emoji_reply = UNSET
        else:
            emoji_reply = ApiNoteFeaturesEmojiReply(_emoji_reply)

        _citation = d.pop("citation", UNSET)
        citation: ApiNoteFeaturesCitation | Unset
        if isinstance(_citation, Unset):
            citation = UNSET
        else:
            citation = ApiNoteFeaturesCitation(_citation)

        api_note_features = cls(
            emoji_reply=emoji_reply,
            citation=citation,
        )

        return api_note_features
