from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.note_permission_role import NotePermissionRole
from ..models.note_publish_type import NotePublishType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.folder_path import FolderPath
    from ..models.simple_user_profile import SimpleUserProfile


T = TypeVar("T", bound="NoteType")


@_attrs_define
class NoteType:
    """
    Attributes:
        write_permission (NotePermissionRole):
        read_permission (NotePermissionRole):
        short_id (str):
        publish_link (str):
        permalink (None | str):
        team_path (None | str):
        user_path (None | str):
        published_at (float | None):
        publish_type (NotePublishType):
        last_change_user (None | SimpleUserProfile):
        tags_updated_at (float | None):
        title_updated_at (float | None):
        created_at (float):
        last_changed_at (float):
        description (str):
        tags (list[str]):
        title (str):
        id (str):
        folder_paths (list[FolderPath] | Unset):
    """

    write_permission: NotePermissionRole
    read_permission: NotePermissionRole
    short_id: str
    publish_link: str
    permalink: None | str
    team_path: None | str
    user_path: None | str
    published_at: float | None
    publish_type: NotePublishType
    last_change_user: None | SimpleUserProfile
    tags_updated_at: float | None
    title_updated_at: float | None
    created_at: float
    last_changed_at: float
    description: str
    tags: list[str]
    title: str
    id: str
    folder_paths: list[FolderPath] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.simple_user_profile import SimpleUserProfile  # noqa: PLC0415

        write_permission = self.write_permission.value

        read_permission = self.read_permission.value

        short_id = self.short_id

        publish_link = self.publish_link

        permalink: None | str
        permalink = self.permalink

        team_path: None | str
        team_path = self.team_path

        user_path: None | str
        user_path = self.user_path

        published_at: float | None
        published_at = self.published_at

        publish_type = self.publish_type.value

        last_change_user: dict[str, Any] | None
        if isinstance(self.last_change_user, SimpleUserProfile):
            last_change_user = self.last_change_user.to_dict()
        else:
            last_change_user = self.last_change_user

        tags_updated_at: float | None
        tags_updated_at = self.tags_updated_at

        title_updated_at: float | None
        title_updated_at = self.title_updated_at

        created_at = self.created_at

        last_changed_at = self.last_changed_at

        description = self.description

        tags = self.tags

        title = self.title

        id = self.id

        folder_paths: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.folder_paths, Unset):
            folder_paths = []
            for folder_paths_item_data in self.folder_paths:
                folder_paths_item = folder_paths_item_data.to_dict()
                folder_paths.append(folder_paths_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "writePermission": write_permission,
                "readPermission": read_permission,
                "shortId": short_id,
                "publishLink": publish_link,
                "permalink": permalink,
                "teamPath": team_path,
                "userPath": user_path,
                "publishedAt": published_at,
                "publishType": publish_type,
                "lastChangeUser": last_change_user,
                "tagsUpdatedAt": tags_updated_at,
                "titleUpdatedAt": title_updated_at,
                "createdAt": created_at,
                "lastChangedAt": last_changed_at,
                "description": description,
                "tags": tags,
                "title": title,
                "id": id,
            }
        )
        if folder_paths is not UNSET:
            field_dict["folderPaths"] = folder_paths

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.folder_path import FolderPath  # noqa: PLC0415
        from ..models.simple_user_profile import SimpleUserProfile  # noqa: PLC0415

        d = dict(src_dict)
        write_permission = NotePermissionRole(d.pop("writePermission"))

        read_permission = NotePermissionRole(d.pop("readPermission"))

        short_id = d.pop("shortId")

        publish_link = d.pop("publishLink")

        def _parse_permalink(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        permalink = _parse_permalink(d.pop("permalink"))

        def _parse_team_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_path = _parse_team_path(d.pop("teamPath"))

        def _parse_user_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_path = _parse_user_path(d.pop("userPath"))

        def _parse_published_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        published_at = _parse_published_at(d.pop("publishedAt"))

        publish_type = NotePublishType(d.pop("publishType"))

        def _parse_last_change_user(data: object) -> None | SimpleUserProfile:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_change_user_type_1 = SimpleUserProfile.from_dict(data)

                return last_change_user_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SimpleUserProfile, data)

        last_change_user = _parse_last_change_user(d.pop("lastChangeUser"))

        def _parse_tags_updated_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        tags_updated_at = _parse_tags_updated_at(d.pop("tagsUpdatedAt"))

        def _parse_title_updated_at(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        title_updated_at = _parse_title_updated_at(d.pop("titleUpdatedAt"))

        created_at = d.pop("createdAt")

        last_changed_at = d.pop("lastChangedAt")

        description = d.pop("description")

        tags = cast(list[str], d.pop("tags"))

        title = d.pop("title")

        id = d.pop("id")

        _folder_paths = d.pop("folderPaths", UNSET)
        folder_paths: list[FolderPath] | Unset = UNSET
        if _folder_paths is not UNSET:
            folder_paths = []
            for folder_paths_item_data in _folder_paths:
                folder_paths_item = FolderPath.from_dict(folder_paths_item_data)

                folder_paths.append(folder_paths_item)

        note_type = cls(
            write_permission=write_permission,
            read_permission=read_permission,
            short_id=short_id,
            publish_link=publish_link,
            permalink=permalink,
            team_path=team_path,
            user_path=user_path,
            published_at=published_at,
            publish_type=publish_type,
            last_change_user=last_change_user,
            tags_updated_at=tags_updated_at,
            title_updated_at=title_updated_at,
            created_at=created_at,
            last_changed_at=last_changed_at,
            description=description,
            tags=tags,
            title=title,
            id=id,
            folder_paths=folder_paths,
        )

        note_type.additional_properties = d
        return note_type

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
