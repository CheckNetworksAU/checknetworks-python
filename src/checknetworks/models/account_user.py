from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="AccountUser")



@_attrs_define
class AccountUser:
    """ A staff login on your wholesale account.

        Attributes:
            brands (list[UUID] | None): The brands the person has, by their ids from `GET /brands`. Null for every brand,
                new ones included. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
            id (str): The user's id, for the user's own routes.
            first_name (str):
            last_name (str): Empty for a login stored without a last name.
            email (str):
            role (str): `owner`, `admin`, `billing` or `readonly`. Example: admin.
            is_active (bool):
            two_factor_enabled (bool): Whether the user has a second factor set up.
            last_login_at (datetime.datetime | None): When the user last signed in to the portal, in UTC.
            created_at (datetime.datetime | None): When the login was created, in UTC.
            updated_at (datetime.datetime | None): When the login last changed, in UTC.
     """

    brands: list[UUID] | None
    id: str
    first_name: str
    last_name: str
    email: str
    role: str
    is_active: bool
    two_factor_enabled: bool
    last_login_at: datetime.datetime | None
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        brands: list[str] | None
        if isinstance(self.brands, list):
            brands = []
            for componentsschemas_person_brands_type_0_item_data in self.brands:
                componentsschemas_person_brands_type_0_item = str(componentsschemas_person_brands_type_0_item_data)
                brands.append(componentsschemas_person_brands_type_0_item)


        else:
            brands = self.brands

        id = self.id

        first_name = self.first_name

        last_name = self.last_name

        email = self.email

        role = self.role

        is_active = self.is_active

        two_factor_enabled = self.two_factor_enabled

        last_login_at: None | str
        if isinstance(self.last_login_at, datetime.datetime):
            last_login_at = self.last_login_at.isoformat()
        else:
            last_login_at = self.last_login_at

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "brands": brands,
            "id": id,
            "firstName": first_name,
            "lastName": last_name,
            "email": email,
            "role": role,
            "isActive": is_active,
            "twoFactorEnabled": two_factor_enabled,
            "lastLoginAt": last_login_at,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_brands(data: object) -> list[UUID] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_person_brands_type_0 = []
                _componentsschemas_person_brands_type_0 = data
                for componentsschemas_person_brands_type_0_item_data in (_componentsschemas_person_brands_type_0):
                    componentsschemas_person_brands_type_0_item = UUID(componentsschemas_person_brands_type_0_item_data)



                    componentsschemas_person_brands_type_0.append(componentsschemas_person_brands_type_0_item)

                return componentsschemas_person_brands_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None, data)

        brands = _parse_brands(d.pop("brands"))


        id = d.pop("id")

        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        email = d.pop("email")

        role = d.pop("role")

        is_active = d.pop("isActive")

        two_factor_enabled = d.pop("twoFactorEnabled")

        def _parse_last_login_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_login_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_login_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_login_at = _parse_last_login_at(d.pop("lastLoginAt"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))


        account_user = cls(
            brands=brands,
            id=id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            role=role,
            is_active=is_active,
            two_factor_enabled=two_factor_enabled,
            last_login_at=last_login_at,
            created_at=created_at,
            updated_at=updated_at,
        )


        account_user.additional_properties = d
        return account_user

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
