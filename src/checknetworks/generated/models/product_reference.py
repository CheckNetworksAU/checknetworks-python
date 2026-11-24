from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.product_specification_reference import ProductSpecificationReference





T = TypeVar("T", bound="ProductReference")



@_attrs_define
class ProductReference:
    """ 
        Attributes:
            product_specification (ProductSpecificationReference | Unset):
     """

    product_specification: ProductSpecificationReference | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_specification_reference import ProductSpecificationReference # noqa: PLC0415
        product_specification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_specification, Unset):
            product_specification = self.product_specification.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if product_specification is not UNSET:
            field_dict["productSpecification"] = product_specification

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_specification_reference import ProductSpecificationReference # noqa: PLC0415
        d = dict(src_dict)
        _product_specification = d.pop("productSpecification", UNSET)
        product_specification: ProductSpecificationReference | Unset
        if isinstance(_product_specification,  Unset):
            product_specification = UNSET
        else:
            product_specification = ProductSpecificationReference.from_dict(_product_specification)




        product_reference = cls(
            product_specification=product_specification,
        )


        product_reference.additional_properties = d
        return product_reference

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
