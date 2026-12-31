from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_partner_scope_body_permissions_item import check_update_partner_scope_body_permissions_item
from ..models.update_partner_scope_body_permissions_item import UpdatePartnerScopeBodyPermissionsItem
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UpdatePartnerScopeBody")



@_attrs_define
class UpdatePartnerScopeBody:
    """ 
        Attributes:
            end_users (list[str]):
            products (list[int]):
            brands (list[UUID] | None | Unset): The brands to give the person, by their ids from `GET /brands`. Null is
                every brand, new ones included. An unknown or closed brand answers `422`. On an account with one brand it
                changes nothing. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
            permissions (list[UpdatePartnerScopeBodyPermissionsItem] | Unset):
     """

    end_users: list[str]
    products: list[int]
    brands: list[UUID] | None | Unset = UNSET
    permissions: list[UpdatePartnerScopeBodyPermissionsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_users = self.end_users



        products = self.products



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

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item: str = permissions_item_data
                permissions.append(permissions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUsers": end_users,
            "products": products,
        })
        if brands is not UNSET:
            field_dict["brands"] = brands
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_users = cast(list[str], d.pop("endUsers"))


        products = cast(list[int], d.pop("products"))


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


        _permissions = d.pop("permissions", UNSET)
        permissions: list[UpdatePartnerScopeBodyPermissionsItem] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for permissions_item_data in _permissions:
                permissions_item = check_update_partner_scope_body_permissions_item(permissions_item_data)



                permissions.append(permissions_item)


        update_partner_scope_body = cls(
            end_users=end_users,
            products=products,
            brands=brands,
            permissions=permissions,
        )


        update_partner_scope_body.additional_properties = d
        return update_partner_scope_body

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
