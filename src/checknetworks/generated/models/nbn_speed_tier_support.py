from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="NbnSpeedTierSupport")



@_attrs_define
class NbnSpeedTierSupport:
    """ 
        Attributes:
            feature_type (str | Unset): The high speed tier. Example: Home Hyperfast.
            supported (bool | Unset):
     """

    feature_type: str | Unset = UNSET
    supported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        feature_type = self.feature_type

        supported = self.supported


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if feature_type is not UNSET:
            field_dict["featureType"] = feature_type
        if supported is not UNSET:
            field_dict["supported"] = supported

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feature_type = d.pop("featureType", UNSET)

        supported = d.pop("supported", UNSET)

        nbn_speed_tier_support = cls(
            feature_type=feature_type,
            supported=supported,
        )


        nbn_speed_tier_support.additional_properties = d
        return nbn_speed_tier_support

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
