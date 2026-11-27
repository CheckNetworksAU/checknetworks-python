from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RestorationSLAProduct")



@_attrs_define
class RestorationSLAProduct:
    """ 
        Attributes:
            name (str | Unset): Name of the Restoration SLA Product
            sku (str | Unset): The unique SKU of the Restoration SLA Product
            type_ (str | Unset): The type of the Product
     """

    name: str | Unset = UNSET
    sku: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sku = self.sku

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if sku is not UNSET:
            field_dict["sku"] = sku
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        sku = d.pop("sku", UNSET)

        type_ = d.pop("@type", UNSET)

        restoration_sla_product = cls(
            name=name,
            sku=sku,
            type_=type_,
        )


        restoration_sla_product.additional_properties = d
        return restoration_sla_product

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
