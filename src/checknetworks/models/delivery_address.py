from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="DeliveryAddress")



@_attrs_define
class DeliveryAddress:
    """ 
        Attributes:
            address_line_1 (str | Unset): Unstructured address line 1
            address_line_2 (str | Unset): Unstructured address line 2
            address_line_3 (str | Unset): Unstructured address line 3
            locality_name (str | Unset): Town / Suburb / Village / Locality
            state_territory_code (str | Unset): State / Territory Code
            post_code (str | Unset): Postal Code
     """

    address_line_1: str | Unset = UNSET
    address_line_2: str | Unset = UNSET
    address_line_3: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    state_territory_code: str | Unset = UNSET
    post_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        address_line_1 = self.address_line_1

        address_line_2 = self.address_line_2

        address_line_3 = self.address_line_3

        locality_name = self.locality_name

        state_territory_code = self.state_territory_code

        post_code = self.post_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if address_line_1 is not UNSET:
            field_dict["addressLine1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["addressLine2"] = address_line_2
        if address_line_3 is not UNSET:
            field_dict["addressLine3"] = address_line_3
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name
        if state_territory_code is not UNSET:
            field_dict["stateTerritoryCode"] = state_territory_code
        if post_code is not UNSET:
            field_dict["postCode"] = post_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_line_1 = d.pop("addressLine1", UNSET)

        address_line_2 = d.pop("addressLine2", UNSET)

        address_line_3 = d.pop("addressLine3", UNSET)

        locality_name = d.pop("localityName", UNSET)

        state_territory_code = d.pop("stateTerritoryCode", UNSET)

        post_code = d.pop("postCode", UNSET)

        delivery_address = cls(
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            address_line_3=address_line_3,
            locality_name=locality_name,
            state_territory_code=state_territory_code,
            post_code=post_code,
        )


        delivery_address.additional_properties = d
        return delivery_address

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
