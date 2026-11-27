from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetDataCapacityResponse200Result")



@_attrs_define
class GetDataCapacityResponse200Result:
    """ 
        Attributes:
            loc_id (str):
            has_capacity (bool): True when the path has room for the services you asked about. False when ordering them
                would take it past what it is sized for.
     """

    loc_id: str
    has_capacity: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        loc_id = self.loc_id

        has_capacity = self.has_capacity


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "hasCapacity": has_capacity,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loc_id = d.pop("locId")

        has_capacity = d.pop("hasCapacity")

        get_data_capacity_response_200_result = cls(
            loc_id=loc_id,
            has_capacity=has_capacity,
        )


        get_data_capacity_response_200_result.additional_properties = d
        return get_data_capacity_response_200_result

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
