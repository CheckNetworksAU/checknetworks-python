from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreatePartnerInviteBody")



@_attrs_define
class CreatePartnerInviteBody:
    """ 
        Attributes:
            email (str):
            first_name (str | Unset): The person's first name. The page they accept on opens with it, for them to correct.
            last_name (str | Unset):
            brands (list[UUID] | None | Unset): The brands to give the person, by their ids from `GET /brands`. Null is
                every brand, new ones included. An unknown or closed brand answers `422`. On an account with one brand it
                changes nothing. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
            end_users (list[str] | Unset):
            products (list[int] | Unset):
     """

    email: str
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    brands: list[UUID] | None | Unset = UNSET
    end_users: list[str] | Unset = UNSET
    products: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        email = self.email

        first_name = self.first_name

        last_name = self.last_name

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

        end_users: list[str] | Unset = UNSET
        if not isinstance(self.end_users, Unset):
            end_users = self.end_users



        products: list[int] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = self.products




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "email": email,
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if brands is not UNSET:
            field_dict["brands"] = brands
        if end_users is not UNSET:
            field_dict["endUsers"] = end_users
        if products is not UNSET:
            field_dict["products"] = products

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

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


        end_users = cast(list[str], d.pop("endUsers", UNSET))


        products = cast(list[int], d.pop("products", UNSET))


        create_partner_invite_body = cls(
            email=email,
            first_name=first_name,
            last_name=last_name,
            brands=brands,
            end_users=end_users,
            products=products,
        )


        create_partner_invite_body.additional_properties = d
        return create_partner_invite_body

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
