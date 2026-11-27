from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreatePartnerInviteBody")



@_attrs_define
class CreatePartnerInviteBody:
    """ 
        Attributes:
            email (str):
            end_users (list[str] | Unset):
            products (list[int] | Unset):
     """

    email: str
    end_users: list[str] | Unset = UNSET
    products: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        email = self.email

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
        if end_users is not UNSET:
            field_dict["endUsers"] = end_users
        if products is not UNSET:
            field_dict["products"] = products

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        end_users = cast(list[str], d.pop("endUsers", UNSET))


        products = cast(list[int], d.pop("products", UNSET))


        create_partner_invite_body = cls(
            email=email,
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
