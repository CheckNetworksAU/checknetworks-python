from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.product_end_user_type import check_product_end_user_type
from ..models.product_end_user_type import ProductEndUserType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ProductEndUser")



@_attrs_define
class ProductEndUser:
    """ 
        Attributes:
            reference (str | Unset): Unique Reference (EUP#) for this End User Party record
            type_ (ProductEndUserType | Unset): The type of End User Party record Example: Residential.
            name (str | Unset): The name of the End User Party
     """

    reference: str | Unset = UNSET
    type_: ProductEndUserType | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: ProductEndUserType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_product_end_user_type(_type_)




        name = d.pop("name", UNSET)

        product_end_user = cls(
            reference=reference,
            type_=type_,
            name=name,
        )


        product_end_user.additional_properties = d
        return product_end_user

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
