from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_instance_reference_product_type import check_product_instance_reference_product_type
from ..models.product_instance_reference_product_type import ProductInstanceReferenceProductType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ProductInstanceReference")



@_attrs_define
class ProductInstanceReference:
    """ 
        Attributes:
            id (str | Unset): The Product Instance reference. Example: PRI000000000000.
            product_type (ProductInstanceReferenceProductType | Unset): The type of Product Example: TC4.
     """

    id: str | Unset = UNSET
    product_type: ProductInstanceReferenceProductType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if product_type is not UNSET:
            field_dict["productType"] = product_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _product_type = d.pop("productType", UNSET)
        product_type: ProductInstanceReferenceProductType | Unset
        if isinstance(_product_type,  Unset):
            product_type = UNSET
        else:
            product_type = check_product_instance_reference_product_type(_product_type)




        product_instance_reference = cls(
            id=id,
            product_type=product_type,
        )


        product_instance_reference.additional_properties = d
        return product_instance_reference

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
