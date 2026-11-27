from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommWorkZone")



@_attrs_define
class OpticommWorkZone:
    """ The carrier's work-zone (community) context for a property, as upstream sends it.

        Attributes:
            type_ (str | Unset):
            primary_access_technology (str | Unset):  Example: FTTP.
            region (str | Unset):  Example: Urban.
            community (str | Unset):
            community_code (str | Unset):
            community_vendor (str | Unset):
            exchange (str | Unset):
            osa_id (str | Unset):
            rfs_date (str | Unset):
            olc_date (str | Unset):
            transition_start (str | Unset):
            transition_end (str | Unset):
            serviceability_class (str | Unset):
     """

    type_: str | Unset = UNSET
    primary_access_technology: str | Unset = UNSET
    region: str | Unset = UNSET
    community: str | Unset = UNSET
    community_code: str | Unset = UNSET
    community_vendor: str | Unset = UNSET
    exchange: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    rfs_date: str | Unset = UNSET
    olc_date: str | Unset = UNSET
    transition_start: str | Unset = UNSET
    transition_end: str | Unset = UNSET
    serviceability_class: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        primary_access_technology = self.primary_access_technology

        region = self.region

        community = self.community

        community_code = self.community_code

        community_vendor = self.community_vendor

        exchange = self.exchange

        osa_id = self.osa_id

        rfs_date = self.rfs_date

        olc_date = self.olc_date

        transition_start = self.transition_start

        transition_end = self.transition_end

        serviceability_class = self.serviceability_class


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if primary_access_technology is not UNSET:
            field_dict["primaryAccessTechnology"] = primary_access_technology
        if region is not UNSET:
            field_dict["region"] = region
        if community is not UNSET:
            field_dict["community"] = community
        if community_code is not UNSET:
            field_dict["communityCode"] = community_code
        if community_vendor is not UNSET:
            field_dict["communityVendor"] = community_vendor
        if exchange is not UNSET:
            field_dict["exchange"] = exchange
        if osa_id is not UNSET:
            field_dict["osaId"] = osa_id
        if rfs_date is not UNSET:
            field_dict["rfsDate"] = rfs_date
        if olc_date is not UNSET:
            field_dict["olcDate"] = olc_date
        if transition_start is not UNSET:
            field_dict["transitionStart"] = transition_start
        if transition_end is not UNSET:
            field_dict["transitionEnd"] = transition_end
        if serviceability_class is not UNSET:
            field_dict["serviceabilityClass"] = serviceability_class

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("@type", UNSET)

        primary_access_technology = d.pop("primaryAccessTechnology", UNSET)

        region = d.pop("region", UNSET)

        community = d.pop("community", UNSET)

        community_code = d.pop("communityCode", UNSET)

        community_vendor = d.pop("communityVendor", UNSET)

        exchange = d.pop("exchange", UNSET)

        osa_id = d.pop("osaId", UNSET)

        rfs_date = d.pop("rfsDate", UNSET)

        olc_date = d.pop("olcDate", UNSET)

        transition_start = d.pop("transitionStart", UNSET)

        transition_end = d.pop("transitionEnd", UNSET)

        serviceability_class = d.pop("serviceabilityClass", UNSET)

        opticomm_work_zone = cls(
            type_=type_,
            primary_access_technology=primary_access_technology,
            region=region,
            community=community,
            community_code=community_code,
            community_vendor=community_vendor,
            exchange=exchange,
            osa_id=osa_id,
            rfs_date=rfs_date,
            olc_date=olc_date,
            transition_start=transition_start,
            transition_end=transition_end,
            serviceability_class=serviceability_class,
        )


        opticomm_work_zone.additional_properties = d
        return opticomm_work_zone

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
