from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_login_permissions_item import check_end_user_login_permissions_item
from ..models.end_user_login_permissions_item import EndUserLoginPermissionsItem
from ..models.end_user_login_role_type_1 import check_end_user_login_role_type_1
from ..models.end_user_login_role_type_1 import EndUserLoginRoleType1
from ..models.end_user_login_role_type_2_type_1 import check_end_user_login_role_type_2_type_1
from ..models.end_user_login_role_type_2_type_1 import EndUserLoginRoleType2Type1
from ..models.end_user_login_role_type_3_type_1 import check_end_user_login_role_type_3_type_1
from ..models.end_user_login_role_type_3_type_1 import EndUserLoginRoleType3Type1
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserLogin")



@_attrs_define
class EndUserLogin:
    """ A login to the end user's own portal.

        Attributes:
            id (UUID): The login's public id.
            email (str):
            role (EndUserLoginRoleType1 | EndUserLoginRoleType2Type1 | EndUserLoginRoleType3Type1 | None): The role with
                exactly the login's `permissions`. Null when no role has them.
            permissions (list[EndUserLoginPermissionsItem]): What the login can do in the end user's portal:

                - `billing`: see and pay bills, and manage payment methods.
                - `technical`: see services, numbers, calls and usage.
                - `changes`: change the account's address and, with `technical`, its service settings.
                - `logins`: invite, change and remove the other logins.
            name (None | str | Unset): The full name, made from `firstName` and `lastName`.
            first_name (str | Unset):
            last_name (str | Unset): Empty for a login stored without a last name.
            last_sign_in_at (datetime.datetime | None | Unset):
     """

    id: UUID
    email: str
    role: EndUserLoginRoleType1 | EndUserLoginRoleType2Type1 | EndUserLoginRoleType3Type1 | None
    permissions: list[EndUserLoginPermissionsItem]
    name: None | str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    last_sign_in_at: datetime.datetime | None | Unset = UNSET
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



        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        first_name = self.first_name

        last_name = self.last_name

        last_sign_in_at: None | str | Unset
        if isinstance(self.last_sign_in_at, Unset):
            last_sign_in_at = UNSET
        elif isinstance(self.last_sign_in_at, datetime.datetime):
            last_sign_in_at = self.last_sign_in_at.isoformat()
        else:
            last_sign_in_at = self.last_sign_in_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "email": email,
            "role": role,
            "permissions": permissions,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if last_sign_in_at is not UNSET:
            field_dict["lastSignInAt"] = last_sign_in_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        email = d.pop("email")

        def _parse_role(data: object) -> EndUserLoginRoleType1 | EndUserLoginRoleType2Type1 | EndUserLoginRoleType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_1 = check_end_user_login_role_type_1(data)



                return role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_2_type_1 = check_end_user_login_role_type_2_type_1(data)



                return role_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_3_type_1 = check_end_user_login_role_type_3_type_1(data)



                return role_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserLoginRoleType1 | EndUserLoginRoleType2Type1 | EndUserLoginRoleType3Type1 | None, data)

        role = _parse_role(d.pop("role"))


        permissions = []
        _permissions = d.pop("permissions")
        for componentsschemas_end_user_login_permissions_item_data in (_permissions):
            componentsschemas_end_user_login_permissions_item = check_end_user_login_permissions_item(componentsschemas_end_user_login_permissions_item_data)



            permissions.append(componentsschemas_end_user_login_permissions_item)


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        def _parse_last_sign_in_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sign_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_sign_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_sign_in_at = _parse_last_sign_in_at(d.pop("lastSignInAt", UNSET))


        end_user_login = cls(
            id=id,
            email=email,
            role=role,
            permissions=permissions,
            name=name,
            first_name=first_name,
            last_name=last_name,
            last_sign_in_at=last_sign_in_at,
        )


        end_user_login.additional_properties = d
        return end_user_login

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
