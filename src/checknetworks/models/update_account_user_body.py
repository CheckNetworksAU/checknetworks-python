from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_account_user_body_role import check_update_account_user_body_role
from ..models.update_account_user_body_role import UpdateAccountUserBodyRole
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UpdateAccountUserBody")



@_attrs_define
class UpdateAccountUserBody:
    """ 
        Attributes:
            first_name (str | Unset): The first name of the user to be modified.
            last_name (str | Unset): The last name of the user to be modified.
            role (UpdateAccountUserBodyRole | Unset): The user's new role.
            brands (list[UUID] | None | Unset): The brands to give the person, by their ids from `GET /brands`. Null is
                every brand, new ones included. An unknown or closed brand answers `422`. On an account with one brand it
                changes nothing. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
     """

    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    role: UpdateAccountUserBodyRole | Unset = UNSET
    brands: list[UUID] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role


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
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if role is not UNSET:
            field_dict["role"] = role
        if brands is not UNSET:
            field_dict["brands"] = brands

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        _role = d.pop("role", UNSET)
        role: UpdateAccountUserBodyRole | Unset
        if isinstance(_role,  Unset):
            role = UNSET
        else:
            role = check_update_account_user_body_role(_role)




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


        update_account_user_body = cls(
            first_name=first_name,
            last_name=last_name,
            role=role,
            brands=brands,
        )


        update_account_user_body.additional_properties = d
        return update_account_user_body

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
