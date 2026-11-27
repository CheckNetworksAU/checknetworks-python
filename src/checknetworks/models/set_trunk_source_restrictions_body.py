from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetTrunkSourceRestrictionsBody")



@_attrs_define
class SetTrunkSourceRestrictionsBody:
    """ 
        Attributes:
            cidrs (list[str]): Source addresses or CIDR ranges: IPv4 no wider than `/24`, IPv6 single hosts only. Example:
                ['203.0.113.10'].
            countries (list[str]): ISO 3166-1 alpha-2 country codes, in any case. Example: ['AU'].
            confirm_lockout (bool | Unset): Save a `cidrs` list that leaves out the address this request came from. Without
                it, that list answers 422. Default: False.
     """

    cidrs: list[str]
    countries: list[str]
    confirm_lockout: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cidrs = self.cidrs



        countries = self.countries



        confirm_lockout = self.confirm_lockout


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cidrs": cidrs,
            "countries": countries,
        })
        if confirm_lockout is not UNSET:
            field_dict["confirmLockout"] = confirm_lockout

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cidrs = cast(list[str], d.pop("cidrs"))


        countries = cast(list[str], d.pop("countries"))


        confirm_lockout = d.pop("confirmLockout", UNSET)

        set_trunk_source_restrictions_body = cls(
            cidrs=cidrs,
            countries=countries,
            confirm_lockout=confirm_lockout,
        )


        set_trunk_source_restrictions_body.additional_properties = d
        return set_trunk_source_restrictions_body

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
