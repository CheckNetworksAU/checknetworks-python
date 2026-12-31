from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_account_user_body_role import check_create_account_user_body_role
from ..models.create_account_user_body_role import CreateAccountUserBodyRole
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateAccountUserBody")



@_attrs_define
class CreateAccountUserBody:
    """ 
        Attributes:
            first_name (str): The first name of the person to invite.
            last_name (str): The last name of the person to invite.
            email (str): The email address to invite. It must not already be in use by another login.
            role (CreateAccountUserBodyRole): What the user may do. `admin` manages the account, its services, users and API
                keys. `billing` sees invoices and payments. `readonly` reads only.
            brands (list[UUID] | None | Unset): The brands to give the person, by their ids from `GET /brands`. Null is
                every brand, new ones included. An unknown or closed brand answers `422`. On an account with one brand it
                changes nothing. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
     """

    first_name: str
    last_name: str
    email: str
    role: CreateAccountUserBodyRole
    brands: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        email = self.email

        role: str = self.role

        brands: list[str] | None | Unset
        if isinstance(self.brands, Unset):
            brands = UNSET
        elif isinstance(self.brands, list):
            brands = []
            for componentsschemas_person_brands_input_type_0_item_data in self.brands:
                componentsschemas_person_brands_input_type_0_item = str(componentsschemas_person_brands_input_type_0_item_data)
                brands.append(componentsschemas_person_brands_input_type_0_item)


        else:
            brands = self.brands


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "firstName": first_name,
            "lastName": last_name,
            "email": email,
            "role": role,
        })
        if brands is not UNSET:
            field_dict["brands"] = brands

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        email = d.pop("email")

        role = check_create_account_user_body_role(d.pop("role"))




        def _parse_brands(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_person_brands_input_type_0 = []
                _componentsschemas_person_brands_input_type_0 = data
                for componentsschemas_person_brands_input_type_0_item_data in (_componentsschemas_person_brands_input_type_0):
                    componentsschemas_person_brands_input_type_0_item = UUID(componentsschemas_person_brands_input_type_0_item_data)



                    componentsschemas_person_brands_input_type_0.append(componentsschemas_person_brands_input_type_0_item)

                return componentsschemas_person_brands_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        brands = _parse_brands(d.pop("brands", UNSET))


        create_account_user_body = cls(
            first_name=first_name,
            last_name=last_name,
            email=email,
            role=role,
            brands=brands,
        )


        create_account_user_body.additional_properties = d
        return create_account_user_body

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
