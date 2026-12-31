from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_login_invite_role_type_1 import check_end_user_login_invite_role_type_1
from ..models.end_user_login_invite_role_type_1 import EndUserLoginInviteRoleType1
from ..models.end_user_login_invite_role_type_2_type_1 import check_end_user_login_invite_role_type_2_type_1
from ..models.end_user_login_invite_role_type_2_type_1 import EndUserLoginInviteRoleType2Type1
from ..models.end_user_login_invite_role_type_3_type_1 import check_end_user_login_invite_role_type_3_type_1
from ..models.end_user_login_invite_role_type_3_type_1 import EndUserLoginInviteRoleType3Type1
from ..models.end_user_login_permissions_item import check_end_user_login_permissions_item
from ..models.end_user_login_permissions_item import EndUserLoginPermissionsItem
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserLoginInvite")



@_attrs_define
class EndUserLoginInvite:
    """ An invite to the end user's portal that has not been accepted or revoked. An invite that ran out is listed with
    `expired` true. You can resend it.

        Attributes:
            id (UUID): The invite's public id.
            email (str):
            role (EndUserLoginInviteRoleType1 | EndUserLoginInviteRoleType2Type1 | EndUserLoginInviteRoleType3Type1 | None):
                The role with exactly the invite's `permissions`. Null when no role has them.
            permissions (list[EndUserLoginPermissionsItem]): What the login can do in the end user's portal:

                - `billing`: see and pay bills, and manage payment methods.
                - `technical`: see services, numbers, calls and usage.
                - `changes`: change the account's address and, with `technical`, its service settings.
                - `logins`: invite, change and remove the other logins.
            first_name (None | str | Unset): Who is invited. They can correct it when they accept. Null when the invite was
                sent without a name.
            last_name (None | str | Unset):
            expires_at (datetime.datetime | None | Unset):
            expired (bool | Unset):
     """

    id: UUID
    email: str
    role: EndUserLoginInviteRoleType1 | EndUserLoginInviteRoleType2Type1 | EndUserLoginInviteRoleType3Type1 | None
    permissions: list[EndUserLoginPermissionsItem]
    first_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    expired: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        role: None | str
        if isinstance(self.role, str):
            role = self.role
        elif isinstance(self.role, str):
            role = self.role
        elif isinstance(self.role, str):
            role = self.role
        else:
            role = self.role

        permissions = []
        for componentsschemas_end_user_login_permissions_item_data in self.permissions:
            componentsschemas_end_user_login_permissions_item: str = componentsschemas_end_user_login_permissions_item_data
            permissions.append(componentsschemas_end_user_login_permissions_item)



        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        expired = self.expired


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "email": email,
            "role": role,
            "permissions": permissions,
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if expired is not UNSET:
            field_dict["expired"] = expired

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        email = d.pop("email")

        def _parse_role(data: object) -> EndUserLoginInviteRoleType1 | EndUserLoginInviteRoleType2Type1 | EndUserLoginInviteRoleType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_1 = check_end_user_login_invite_role_type_1(data)



                return role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_2_type_1 = check_end_user_login_invite_role_type_2_type_1(data)



                return role_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_3_type_1 = check_end_user_login_invite_role_type_3_type_1(data)



                return role_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserLoginInviteRoleType1 | EndUserLoginInviteRoleType2Type1 | EndUserLoginInviteRoleType3Type1 | None, data)

        role = _parse_role(d.pop("role"))


        permissions = []
        _permissions = d.pop("permissions")
        for componentsschemas_end_user_login_permissions_item_data in (_permissions):
            componentsschemas_end_user_login_permissions_item = check_end_user_login_permissions_item(componentsschemas_end_user_login_permissions_item_data)



            permissions.append(componentsschemas_end_user_login_permissions_item)


        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))


        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        expired = d.pop("expired", UNSET)

        end_user_login_invite = cls(
            id=id,
            email=email,
            role=role,
            permissions=permissions,
            first_name=first_name,
            last_name=last_name,
            expires_at=expires_at,
            expired=expired,
        )


        end_user_login_invite.additional_properties = d
        return end_user_login_invite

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
