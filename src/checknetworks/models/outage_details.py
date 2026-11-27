from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.outage_details_severity import check_outage_details_severity
from ..models.outage_details_severity import OutageDetailsSeverity
from ..models.outage_details_type import check_outage_details_type
from ..models.outage_details_type import OutageDetailsType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.outage_window import OutageWindow





T = TypeVar("T", bound="OutageDetails")



@_attrs_define
class OutageDetails:
    """ 
        Attributes:
            type_ (OutageDetailsType | Unset): The Type of Outage that occurred Example: Planned Network Maintenance.
            severity (OutageDetailsSeverity | Unset): The estimated severity of the Outage Example: Minor.
            duration (str | Unset): The estimated duration of the Outage
            cause (str | Unset): A brief description on the cause of the Outage
            comment (str | Unset): Additional comment on the Outage
            window (OutageWindow | Unset):
     """

    type_: OutageDetailsType | Unset = UNSET
    severity: OutageDetailsSeverity | Unset = UNSET
    duration: str | Unset = UNSET
    cause: str | Unset = UNSET
    comment: str | Unset = UNSET
    window: OutageWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage_window import OutageWindow # noqa: PLC0415
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity


        duration = self.duration

        cause = self.cause

        comment = self.comment

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if severity is not UNSET:
            field_dict["severity"] = severity
        if duration is not UNSET:
            field_dict["duration"] = duration
        if cause is not UNSET:
            field_dict["cause"] = cause
        if comment is not UNSET:
            field_dict["comment"] = comment
        if window is not UNSET:
            field_dict["window"] = window

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outage_window import OutageWindow # noqa: PLC0415
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: OutageDetailsType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_outage_details_type(_type_)




        _severity = d.pop("severity", UNSET)
        severity: OutageDetailsSeverity | Unset
        if isinstance(_severity,  Unset):
            severity = UNSET
        else:
            severity = check_outage_details_severity(_severity)




        duration = d.pop("duration", UNSET)

        cause = d.pop("cause", UNSET)

        comment = d.pop("comment", UNSET)

        _window = d.pop("window", UNSET)
        window: OutageWindow | Unset
        if isinstance(_window,  Unset):
            window = UNSET
        else:
            window = OutageWindow.from_dict(_window)




        outage_details = cls(
            type_=type_,
            severity=severity,
            duration=duration,
            cause=cause,
            comment=comment,
            window=window,
        )


        outage_details.additional_properties = d
        return outage_details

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
