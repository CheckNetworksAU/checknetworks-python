from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.post_vpn_users_body_users_item import PostVpnUsersBodyUsersItem





T = TypeVar("T", bound="PostVpnUsersBody")



@_attrs_define
class PostVpnUsersBody:
    """ Send exactly one of `names` and `users`.

        Attributes:
            group_id (UUID): The group the users join.
            names (list[str] | Unset): Each user's name, one user per name.
            users (list[PostVpnUsersBodyUsersItem] | Unset): One entry per user, with its name and, if you want, your own
                `externalRef` and `metadata`. The alternative to `names`.
            end_user (None | str | Unset): The end user the seats are for, by its number. They then appear on that end
                user's own portal, where it downloads and resets its profiles.
     """

    group_id: UUID
    names: list[str] | Unset = UNSET
    users: list[PostVpnUsersBodyUsersItem] | Unset = UNSET
    end_user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_vpn_users_body_users_item import PostVpnUsersBodyUsersItem # noqa: PLC0415
        group_id = str(self.group_id)

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names



        users: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.users, Unset):
            users = []
            for users_item_data in self.users:
                users_item = users_item_data.to_dict()
                users.append(users_item)



        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "groupId": group_id,
        })
        if names is not UNSET:
            field_dict["names"] = names
        if users is not UNSET:
            field_dict["users"] = users
        if end_user is not UNSET:
            field_dict["endUser"] = end_user

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_vpn_users_body_users_item import PostVpnUsersBodyUsersItem # noqa: PLC0415
        d = dict(src_dict)
        group_id = UUID(d.pop("groupId"))




        names = cast(list[str], d.pop("names", UNSET))


        _users = d.pop("users", UNSET)
        users: list[PostVpnUsersBodyUsersItem] | Unset = UNSET
        if _users is not UNSET:
            users = []
            for users_item_data in _users:
                users_item = PostVpnUsersBodyUsersItem.from_dict(users_item_data)



                users.append(users_item)


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        post_vpn_users_body = cls(
            group_id=group_id,
            names=names,
            users=users,
            end_user=end_user,
        )


        post_vpn_users_body.additional_properties = d
        return post_vpn_users_body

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
