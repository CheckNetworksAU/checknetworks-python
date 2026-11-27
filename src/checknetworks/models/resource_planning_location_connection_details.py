from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ResourcePlanningLocationConnectionDetails")



@_attrs_define
class ResourcePlanningLocationConnectionDetails:
    """ Connection status and key service dates for the location.

        Attributes:
            location_status (str | Unset): Current status of the location (e.g. Active).
            rfs_date (str | Unset): Ready-For-Service date.
            rtc_date (str | Unset): Ready-To-Connect date.
     """

    location_status: str | Unset = UNSET
    rfs_date: str | Unset = UNSET
    rtc_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        location_status = self.location_status

        rfs_date = self.rfs_date

        rtc_date = self.rtc_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if location_status is not UNSET:
            field_dict["locationStatus"] = location_status
        if rfs_date is not UNSET:
            field_dict["RFSDate"] = rfs_date
        if rtc_date is not UNSET:
            field_dict["RTCDate"] = rtc_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        location_status = d.pop("locationStatus", UNSET)

        rfs_date = d.pop("RFSDate", UNSET)

        rtc_date = d.pop("RTCDate", UNSET)

        resource_planning_location_connection_details = cls(
            location_status=location_status,
            rfs_date=rfs_date,
            rtc_date=rtc_date,
        )


        resource_planning_location_connection_details.additional_properties = d
        return resource_planning_location_connection_details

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
