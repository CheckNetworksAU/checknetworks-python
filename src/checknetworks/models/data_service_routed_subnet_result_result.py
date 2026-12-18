from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DataServiceRoutedSubnetResultResult")



@_attrs_define
class DataServiceRoutedSubnetResultResult:
    """ 
        Attributes:
            id (str): The service's product reference. Example: PRI000123456789.
            routed_subnet (str): The routed /29. Example: 203.0.113.8/29.
     """

    id: str
    routed_subnet: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        routed_subnet = self.routed_subnet


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "routedSubnet": routed_subnet,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        routed_subnet = d.pop("routedSubnet")

        data_service_routed_subnet_result_result = cls(
            id=id,
            routed_subnet=routed_subnet,
        )


        data_service_routed_subnet_result_result.additional_properties = d
        return data_service_routed_subnet_result_result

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
