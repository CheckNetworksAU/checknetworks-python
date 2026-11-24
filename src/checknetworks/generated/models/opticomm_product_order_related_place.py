from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommProductOrderRelatedPlace")



@_attrs_define
class OpticommProductOrderRelatedPlace:
    """ The property the order is for.

        Attributes:
            id (str | Unset): The Opticomm Property ID (OPC #). Example: OPC000000016441.
            href (str | Unset): Link to the property on the Check Networks API.
            name (str | Unset):
            referred_type (str | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    name: str | Unset = UNSET
    referred_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        name = self.name

        referred_type = self.referred_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if name is not UNSET:
            field_dict["name"] = name
        if referred_type is not UNSET:
            field_dict["@referredType"] = referred_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        name = d.pop("name", UNSET)

        referred_type = d.pop("@referredType", UNSET)

        opticomm_product_order_related_place = cls(
            id=id,
            href=href,
            name=name,
            referred_type=referred_type,
        )


        opticomm_product_order_related_place.additional_properties = d
        return opticomm_product_order_related_place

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
