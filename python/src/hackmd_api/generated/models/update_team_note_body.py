from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.note_permission_role import NotePermissionRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamNoteBody")


@_attrs_define
class UpdateTeamNoteBody:
    """The properties to update on the team note. Omit description to leave it unchanged, use a string (including an empty
    string) to set it, or null to remove its metadata.

        Attributes:
            parent_folder_id (None | str | Unset):
            permalink (str | Unset):
            write_permission (NotePermissionRole | Unset):
            read_permission (NotePermissionRole | Unset):
            content (str | Unset):
            description (None | str | Unset):
            tags (list[str] | Unset):
            title (str | Unset):
    """

    parent_folder_id: None | str | Unset = UNSET
    permalink: str | Unset = UNSET
    write_permission: NotePermissionRole | Unset = UNSET
    read_permission: NotePermissionRole | Unset = UNSET
    content: str | Unset = UNSET
    description: None | str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        parent_folder_id: None | str | Unset
        if isinstance(self.parent_folder_id, Unset):
            parent_folder_id = UNSET
        else:
            parent_folder_id = self.parent_folder_id

        permalink = self.permalink

        write_permission: str | Unset = UNSET
        if not isinstance(self.write_permission, Unset):
            write_permission = self.write_permission.value

        read_permission: str | Unset = UNSET
        if not isinstance(self.read_permission, Unset):
            read_permission = self.read_permission.value

        content = self.content

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if parent_folder_id is not UNSET:
            field_dict["parentFolderId"] = parent_folder_id
        if permalink is not UNSET:
            field_dict["permalink"] = permalink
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
        d = dict(src_dict)

        def _parse_parent_folder_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_folder_id = _parse_parent_folder_id(d.pop("parentFolderId", UNSET))

        permalink = d.pop("permalink", UNSET)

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

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        title = d.pop("title", UNSET)

        update_team_note_body = cls(
            parent_folder_id=parent_folder_id,
            permalink=permalink,
            write_permission=write_permission,
            read_permission=read_permission,
            content=content,
            description=description,
            tags=tags,
            title=title,
        )

        update_team_note_body.additional_properties = d
        return update_team_note_body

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
