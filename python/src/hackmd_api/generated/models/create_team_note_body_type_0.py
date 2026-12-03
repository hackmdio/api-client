from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.comment_permission_type import CommentPermissionType
from ..models.note_permission_role import NotePermissionRole
from ..models.suggest_edit_permission_type import SuggestEditPermissionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_note_features import ApiNoteFeatures


T = TypeVar("T", bound="CreateTeamNoteBodyType0")


@_attrs_define
class CreateTeamNoteBodyType0:
    """
    Attributes:
        origin (str | Unset):
        parent_folder_id (str | Unset):
        permalink (str | Unset):
        note_features (ApiNoteFeatures | Unset):
        suggest_edit_permission (SuggestEditPermissionType | Unset):
        comment_permission (CommentPermissionType | Unset):
        write_permission (NotePermissionRole | Unset):
        read_permission (NotePermissionRole | Unset):
        content (str | Unset):
        description (str | Unset):
        tags (list[str] | Unset):
        title (str | Unset):
    """

    origin: str | Unset = UNSET
    parent_folder_id: str | Unset = UNSET
    permalink: str | Unset = UNSET
    note_features: ApiNoteFeatures | Unset = UNSET
    suggest_edit_permission: SuggestEditPermissionType | Unset = UNSET
    comment_permission: CommentPermissionType | Unset = UNSET
    write_permission: NotePermissionRole | Unset = UNSET
    read_permission: NotePermissionRole | Unset = UNSET
    content: str | Unset = UNSET
    description: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        origin = self.origin

        parent_folder_id = self.parent_folder_id

        permalink = self.permalink

        note_features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.note_features, Unset):
            note_features = self.note_features.to_dict()

        suggest_edit_permission: str | Unset = UNSET
        if not isinstance(self.suggest_edit_permission, Unset):
            suggest_edit_permission = self.suggest_edit_permission.value

        comment_permission: str | Unset = UNSET
        if not isinstance(self.comment_permission, Unset):
            comment_permission = self.comment_permission.value

        write_permission: str | Unset = UNSET
        if not isinstance(self.write_permission, Unset):
            write_permission = self.write_permission.value

        read_permission: str | Unset = UNSET
        if not isinstance(self.read_permission, Unset):
            read_permission = self.read_permission.value

        content = self.content

        description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if origin is not UNSET:
            field_dict["origin"] = origin
        if parent_folder_id is not UNSET:
            field_dict["parentFolderId"] = parent_folder_id
        if permalink is not UNSET:
            field_dict["permalink"] = permalink
        if note_features is not UNSET:
            field_dict["noteFeatures"] = note_features
        if suggest_edit_permission is not UNSET:
            field_dict["suggestEditPermission"] = suggest_edit_permission
        if comment_permission is not UNSET:
            field_dict["commentPermission"] = comment_permission
        if write_permission is not UNSET:
            field_dict["writePermission"] = write_permission
        if read_permission is not UNSET:
            field_dict["readPermission"] = read_permission
        if content is not UNSET:
            field_dict["content"] = content
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_note_features import ApiNoteFeatures  # noqa: PLC0415

        d = dict(src_dict)
        origin = d.pop("origin", UNSET)

        parent_folder_id = d.pop("parentFolderId", UNSET)

        permalink = d.pop("permalink", UNSET)

        _note_features = d.pop("noteFeatures", UNSET)
        note_features: ApiNoteFeatures | Unset
        if isinstance(_note_features, Unset):
            note_features = UNSET
        else:
            note_features = ApiNoteFeatures.from_dict(_note_features)

        _suggest_edit_permission = d.pop("suggestEditPermission", UNSET)
        suggest_edit_permission: SuggestEditPermissionType | Unset
        if isinstance(_suggest_edit_permission, Unset):
            suggest_edit_permission = UNSET
        else:
            suggest_edit_permission = SuggestEditPermissionType(_suggest_edit_permission)

        _comment_permission = d.pop("commentPermission", UNSET)
        comment_permission: CommentPermissionType | Unset
        if isinstance(_comment_permission, Unset):
            comment_permission = UNSET
        else:
            comment_permission = CommentPermissionType(_comment_permission)

        _write_permission = d.pop("writePermission", UNSET)
        write_permission: NotePermissionRole | Unset
        if isinstance(_write_permission, Unset):
            write_permission = UNSET
        else:
            write_permission = NotePermissionRole(_write_permission)

        _read_permission = d.pop("readPermission", UNSET)
        read_permission: NotePermissionRole | Unset
        if isinstance(_read_permission, Unset):
            read_permission = UNSET
        else:
            read_permission = NotePermissionRole(_read_permission)

        content = d.pop("content", UNSET)

        description = d.pop("description", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        title = d.pop("title", UNSET)

        create_team_note_body_type_0 = cls(
            origin=origin,
            parent_folder_id=parent_folder_id,
            permalink=permalink,
            note_features=note_features,
            suggest_edit_permission=suggest_edit_permission,
            comment_permission=comment_permission,
            write_permission=write_permission,
            read_permission=read_permission,
            content=content,
            description=description,
            tags=tags,
            title=title,
        )

        create_team_note_body_type_0.additional_properties = d
        return create_team_note_body_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
