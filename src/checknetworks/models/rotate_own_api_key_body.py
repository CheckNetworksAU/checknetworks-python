from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RotateOwnApiKeyBody")



@_attrs_define
class RotateOwnApiKeyBody:
    """ 
        Attributes:
            rotation_overlap_hours (int | Unset): How long the old secret keeps working, in hours. Default: 24.
     """

    rotation_overlap_hours: int | Unset = 24
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        rotation_overlap_hours = self.rotation_overlap_hours


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if rotation_overlap_hours is not UNSET:
            field_dict["rotationOverlapHours"] = rotation_overlap_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rotation_overlap_hours = d.pop("rotationOverlapHours", UNSET)

        rotate_own_api_key_body = cls(
            rotation_overlap_hours=rotation_overlap_hours,
        )


        rotate_own_api_key_body.additional_properties = d
        return rotate_own_api_key_body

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
