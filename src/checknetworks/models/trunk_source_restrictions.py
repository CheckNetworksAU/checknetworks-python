from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TrunkSourceRestrictions")



@_attrs_define
class TrunkSourceRestrictions:
    """ Where a trunk's SIP credentials may be used from. We refuse a call that authenticates with the credentials from
    anywhere else. A stolen password is no use elsewhere. Both lists empty means no restriction. The trunk's IP list
    (`/trunks/{username}/ips`) is separate. It lets calls in without registering.

        Attributes:
            cidrs (list[str]): Public source addresses or CIDR ranges. IPv4 ranges are no wider than `/24`. IPv6 entries are
                single hosts (`/128`). We store a bare address as `/32` or `/128`. Example: ['203.0.113.10/32'].
            countries (list[str]): ISO 3166-1 alpha-2 country codes, upper case. The United Kingdom is `GB`, not `UK`.
                Example: ['AU', 'NZ'].
     """

    cidrs: list[str]
    countries: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cidrs = self.cidrs



        countries = self.countries




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cidrs": cidrs,
            "countries": countries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cidrs = cast(list[str], d.pop("cidrs"))


        countries = cast(list[str], d.pop("countries"))


        trunk_source_restrictions = cls(
            cidrs=cidrs,
            countries=countries,
        )


        trunk_source_restrictions.additional_properties = d
        return trunk_source_restrictions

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
