from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.partner_permissions_item import check_partner_permissions_item
from ..models.partner_permissions_item import PartnerPermissionsItem
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.partner_product_ref import PartnerProductRef





T = TypeVar("T", bound="Partner")



@_attrs_define
class Partner:
    """ A partner: a login that sees only the end users, products and permissions you give it.

        Attributes:
            brands (list[UUID] | None): The brands the person has, by their ids from `GET /brands`. Null for every brand,
                new ones included. Example: ['0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10'].
            id (str): The partner's id, as in the commission routes. Example: 1f6b9a2c-0d3e-4c7a-8b1e-2a9d5c6e7f80.
            name (str): The full name, made from `firstName` and `lastName`.
            email (str):
            is_active (bool):
            last_sign_in_at (datetime.datetime | None):
            end_users (list[str]): The end users the partner may reach, by end-user number. Example: ['204511'].
            products (list[PartnerProductRef]): The products the partner may sell.
            permissions (list[PartnerPermissionsItem]): What else the partner may do for its end users.
            created_at (datetime.datetime | None):
            updated_at (datetime.datetime | None):
            first_name (str | Unset):
            last_name (str | Unset): Empty for a login stored without a last name.
     """

    brands: list[UUID] | None
    id: str
    name: str
    email: str
    is_active: bool
    last_sign_in_at: datetime.datetime | None
    end_users: list[str]
    products: list[PartnerProductRef]
    permissions: list[PartnerPermissionsItem]
    created_at: datetime.datetime | None
    updated_at: datetime.datetime | None
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.partner_product_ref import PartnerProductRef # noqa: PLC0415
        brands: list[str] | None
        if isinstance(self.brands, list):
            brands = []
            for componentsschemas_person_brands_type_0_item_data in self.brands:
                componentsschemas_person_brands_type_0_item = str(componentsschemas_person_brands_type_0_item_data)
                brands.append(componentsschemas_person_brands_type_0_item)


        else:
            brands = self.brands

        id = self.id

        name = self.name

        email = self.email

        is_active = self.is_active

        last_sign_in_at: None | str
        if isinstance(self.last_sign_in_at, datetime.datetime):
            last_sign_in_at = self.last_sign_in_at.isoformat()
        else:
            last_sign_in_at = self.last_sign_in_at

        end_users = self.end_users



        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)



        permissions = []
        for permissions_item_data in self.permissions:
            permissions_item: str = permissions_item_data
            permissions.append(permissions_item)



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

        first_name = self.first_name

        last_name = self.last_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "brands": brands,
            "id": id,
            "name": name,
            "email": email,
            "isActive": is_active,
            "lastSignInAt": last_sign_in_at,
            "endUsers": end_users,
            "products": products,
            "permissions": permissions,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.partner_product_ref import PartnerProductRef # noqa: PLC0415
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

        name = d.pop("name")

        email = d.pop("email")

        is_active = d.pop("isActive")

        def _parse_last_sign_in_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sign_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_sign_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_sign_in_at = _parse_last_sign_in_at(d.pop("lastSignInAt"))


        end_users = cast(list[str], d.pop("endUsers"))


        products = []
        _products = d.pop("products")
        for products_item_data in (_products):
            products_item = PartnerProductRef.from_dict(products_item_data)



            products.append(products_item)


        permissions = []
        _permissions = d.pop("permissions")
        for permissions_item_data in (_permissions):
            permissions_item = check_partner_permissions_item(permissions_item_data)



            permissions.append(permissions_item)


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


        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        partner = cls(
            brands=brands,
            id=id,
            name=name,
            email=email,
            is_active=is_active,
            last_sign_in_at=last_sign_in_at,
            end_users=end_users,
            products=products,
            permissions=permissions,
            created_at=created_at,
            updated_at=updated_at,
            first_name=first_name,
            last_name=last_name,
        )


        partner.additional_properties = d
        return partner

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
