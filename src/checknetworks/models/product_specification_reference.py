from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ProductSpecificationReference")



@_attrs_define
class ProductSpecificationReference:
    """ 
        Attributes:
            id (str | Unset): Unique identifier of the product specification.
            name (str | Unset): Name of the product specification
            version (str | Unset): Version of the product specification.
            specification_type (str | Unset):
     """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    version: str | Unset = UNSET
    specification_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        version = self.version

        specification_type = self.specification_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if version is not UNSET:
            field_dict["version"] = version
        if specification_type is not UNSET:
            field_dict["specificationType"] = specification_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        version = d.pop("version", UNSET)

        specification_type = d.pop("specificationType", UNSET)

        product_specification_reference = cls(
            id=id,
            name=name,
            version=version,
            specification_type=specification_type,
        )


        product_specification_reference.additional_properties = d
        return product_specification_reference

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
