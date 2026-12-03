from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team import Team


T = TypeVar("T", bound="User")


@_attrs_define
class User:
    """
    Attributes:
        id (str):
        email (None | str):
        name (str):
        user_path (str):
        photo (str):
        teams (list[Team]):
        upgraded (bool):
        Teams (list[Team] | Unset):
    """

    id: str
    email: None | str
    name: str
    user_path: str
    photo: str
    teams: list[Team]
    upgraded: bool
    Teams: list[Team] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email: None | str
        email = self.email

        name = self.name

        user_path = self.user_path

        photo = self.photo

        teams = []
        for teams_item_data in self.teams:
            teams_item = teams_item_data.to_dict()
            teams.append(teams_item)

        upgraded = self.upgraded

        Teams: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.Teams, Unset):
            Teams = []
            for teams_item_data in self.Teams:
                teams_item = teams_item_data.to_dict()
                Teams.append(teams_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "email": email,
                "name": name,
                "userPath": user_path,
                "photo": photo,
                "teams": teams,
                "upgraded": upgraded,
            }
        )
        if Teams is not UNSET:
            field_dict["Teams"] = Teams

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team import Team  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        name = d.pop("name")

        user_path = d.pop("userPath")

        photo = d.pop("photo")

        teams = []
        _teams = d.pop("teams")
        for teams_item_data in _teams:
            teams_item = Team.from_dict(teams_item_data)

            teams.append(teams_item)

        upgraded = d.pop("upgraded")

        _Teams = d.pop("Teams", UNSET)
        Teams: list[Team] | Unset = UNSET
        if _Teams is not UNSET:
            Teams = []
            for teams_item_data in _Teams:
                teams_item = Team.from_dict(teams_item_data)

                Teams.append(teams_item)

        user = cls(
            id=id,
            email=email,
            name=name,
            user_path=user_path,
            photo=photo,
            teams=teams,
            upgraded=upgraded,
            Teams=Teams,
        )

        return user
