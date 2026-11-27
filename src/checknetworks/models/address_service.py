from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AddressService")



@_attrs_define
class AddressService:
    """ 
        Attributes:
            pri (str): The Primary Reference Identifier for the NBN Service. Example: PRI000000000000.
            avc (str): The AVC Reference Identifier for the NBN Service. Example: AVC000000000000.
            bandwidth (None | str): The bandwidth of the NBN Service. Null when the service carries no plan. Example:
                D25-100_U5-40_Mbps_TC4_P.
            reference (None | str): Your reference for the NBN Service. Null when you have not set one.
     """

    pri: str
    avc: str
    bandwidth: None | str
    reference: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        pri = self.pri

        avc = self.avc

        bandwidth: None | str
        bandwidth = self.bandwidth

        reference: None | str
        reference = self.reference


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "pri": pri,
            "avc": avc,
            "bandwidth": bandwidth,
            "reference": reference,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pri = d.pop("pri")

        avc = d.pop("avc")

        def _parse_bandwidth(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bandwidth = _parse_bandwidth(d.pop("bandwidth"))


        def _parse_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reference = _parse_reference(d.pop("reference"))


        address_service = cls(
            pri=pri,
            avc=avc,
            bandwidth=bandwidth,
            reference=reference,
        )


        address_service.additional_properties = d
        return address_service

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
