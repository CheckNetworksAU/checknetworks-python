from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="OpticommSiteRestrictionSupportingRelatedSiteBoundaries")



@_attrs_define
class OpticommSiteRestrictionSupportingRelatedSiteBoundaries:
    """ 
        Attributes:
            region (str | Unset):  Example: Urban.
            community (str | Unset):
            community_code (str | Unset):
            community_vendor (str | Unset):
            exchange (str | Unset):
            osa_id (str | Unset):
            rfs_date (datetime.date | Unset):
            olc_date (datetime.date | Unset):
            transition_start (datetime.date | Unset):
            transition_end (datetime.date | Unset):
            base_type (str | Unset):
            schema_location (str | Unset):
            type_ (str | Unset):
     """

    region: str | Unset = UNSET
    community: str | Unset = UNSET
    community_code: str | Unset = UNSET
    community_vendor: str | Unset = UNSET
    exchange: str | Unset = UNSET
    osa_id: str | Unset = UNSET
    rfs_date: datetime.date | Unset = UNSET
    olc_date: datetime.date | Unset = UNSET
    transition_start: datetime.date | Unset = UNSET
    transition_end: datetime.date | Unset = UNSET
    base_type: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        region = self.region

        community = self.community

        community_code = self.community_code

        community_vendor = self.community_vendor

        exchange = self.exchange

        osa_id = self.osa_id

        rfs_date: str | Unset = UNSET
        if not isinstance(self.rfs_date, Unset):
            rfs_date = self.rfs_date.isoformat()

        olc_date: str | Unset = UNSET
        if not isinstance(self.olc_date, Unset):
            olc_date = self.olc_date.isoformat()

        transition_start: str | Unset = UNSET
        if not isinstance(self.transition_start, Unset):
            transition_start = self.transition_start.isoformat()

        transition_end: str | Unset = UNSET
        if not isinstance(self.transition_end, Unset):
            transition_end = self.transition_end.isoformat()

        base_type = self.base_type

        schema_location = self.schema_location

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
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
        if base_type is not UNSET:
            field_dict["@baseType"] = base_type
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = d.pop("region", UNSET)

        community = d.pop("community", UNSET)

        community_code = d.pop("communityCode", UNSET)

        community_vendor = d.pop("communityVendor", UNSET)

        exchange = d.pop("exchange", UNSET)

        osa_id = d.pop("osaId", UNSET)

        _rfs_date = d.pop("rfsDate", UNSET)
        rfs_date: datetime.date | Unset
        if isinstance(_rfs_date,  Unset):
            rfs_date = UNSET
        else:
            rfs_date = datetime.date.fromisoformat(_rfs_date)




        _olc_date = d.pop("olcDate", UNSET)
        olc_date: datetime.date | Unset
        if isinstance(_olc_date,  Unset):
            olc_date = UNSET
        else:
            olc_date = datetime.date.fromisoformat(_olc_date)




        _transition_start = d.pop("transitionStart", UNSET)
        transition_start: datetime.date | Unset
        if isinstance(_transition_start,  Unset):
            transition_start = UNSET
        else:
            transition_start = datetime.date.fromisoformat(_transition_start)




        _transition_end = d.pop("transitionEnd", UNSET)
        transition_end: datetime.date | Unset
        if isinstance(_transition_end,  Unset):
            transition_end = UNSET
        else:
            transition_end = datetime.date.fromisoformat(_transition_end)




        base_type = d.pop("@baseType", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        type_ = d.pop("@type", UNSET)

        opticomm_site_restriction_supporting_related_site_boundaries = cls(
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
            base_type=base_type,
            schema_location=schema_location,
            type_=type_,
        )


        opticomm_site_restriction_supporting_related_site_boundaries.additional_properties = d
        return opticomm_site_restriction_supporting_related_site_boundaries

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
