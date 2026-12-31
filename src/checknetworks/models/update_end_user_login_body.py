from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_login_permissions_item import check_end_user_login_permissions_item
from ..models.end_user_login_permissions_item import EndUserLoginPermissionsItem
from ..models.update_end_user_login_body_role import check_update_end_user_login_body_role
from ..models.update_end_user_login_body_role import UpdateEndUserLoginBodyRole
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateEndUserLoginBody")



@_attrs_define
class UpdateEndUserLoginBody:
    """ 
        Attributes:
            role (UpdateEndUserLoginBodyRole | Unset): A set of permissions by name: `owner` and `admin` have all of
                them, `billing` has `billing`, and `technical` has `technical`.
            permissions (list[EndUserLoginPermissionsItem] | Unset): What the login can do in the end user's portal:

                - `billing`: see and pay bills, and manage payment methods.
                - `technical`: see services, numbers, calls and usage.
                - `changes`: change the account's address and, with `technical`, its service settings.
                - `logins`: invite, change and remove the other logins.
            first_name (str | Unset):
            last_name (str | Unset):
     """

    role: UpdateEndUserLoginBodyRole | Unset = UNSET
    permissions: list[EndUserLoginPermissionsItem] | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role


        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for componentsschemas_end_user_login_permissions_item_data in self.permissions:
                componentsschemas_end_user_login_permissions_item: str = componentsschemas_end_user_login_permissions_item_data
                permissions.append(componentsschemas_end_user_login_permissions_item)



        first_name = self.first_name

        last_name = self.last_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if role is not UNSET:
            field_dict["role"] = role
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _role = d.pop("role", UNSET)
        role: UpdateEndUserLoginBodyRole | Unset
        if isinstance(_role,  Unset):
            role = UNSET
        else:
            role = check_update_end_user_login_body_role(_role)




        _permissions = d.pop("permissions", UNSET)
        permissions: list[EndUserLoginPermissionsItem] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for componentsschemas_end_user_login_permissions_item_data in _permissions:
                componentsschemas_end_user_login_permissions_item = check_end_user_login_permissions_item(componentsschemas_end_user_login_permissions_item_data)



                permissions.append(componentsschemas_end_user_login_permissions_item)


        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        update_end_user_login_body = cls(
            role=role,
            permissions=permissions,
            first_name=first_name,
            last_name=last_name,
        )


        update_end_user_login_body.additional_properties = d
        return update_end_user_login_body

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
