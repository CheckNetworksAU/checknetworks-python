from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="FibreUpliftFilters")



@_attrs_define
class FibreUpliftFilters:
    """ 
        Attributes:
            postcode (str | Unset): Postcode
            locality_name (str | Unset): Suburb
     """

    postcode: str | Unset = UNSET
    locality_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        postcode = self.postcode

        locality_name = self.locality_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if postcode is not UNSET:
            field_dict["postcode"] = postcode
        if locality_name is not UNSET:
            field_dict["localityName"] = locality_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        postcode = d.pop("postcode", UNSET)

        locality_name = d.pop("localityName", UNSET)

        fibre_uplift_filters = cls(
            postcode=postcode,
            locality_name=locality_name,
        )


        fibre_uplift_filters.additional_properties = d
        return fibre_uplift_filters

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
