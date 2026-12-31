from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateLifeThreateningReportBody")



@_attrs_define
class CreateLifeThreateningReportBody:
    """ 
        Attributes:
            end_user (str): The number of the end user who got it. Example: 820412.
            number (str): Their number that got the call or message. Example: +61730000001.
            times (str): The date and time of each call or message. Example: 21 December 9.14 pm and 9.20 pm.
            detail (str): What was said or sent, and whether they have spoken to the police.
            sender_number (None | str | Unset): The number it came from. Leave it out when it is not shown. Example:
                +61730000002.
            police_reference (None | str | Unset): The police reference, if there is one. Don't wait for it.
            police_station (None | str | Unset): The police station or department that has the report. Example: Fortitude
                Valley Police Station.
            officer_name (None | str | Unset): The police officer's name. Example: Senior Constable A. Person.
            officer_contact (None | str | Unset): The police officer's phone number or email. Example: 07 3000 0009.
     """

    end_user: str
    number: str
    times: str
    detail: str
    sender_number: None | str | Unset = UNSET
    police_reference: None | str | Unset = UNSET
    police_station: None | str | Unset = UNSET
    officer_name: None | str | Unset = UNSET
    officer_contact: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        number = self.number

        times = self.times

        detail = self.detail

        sender_number: None | str | Unset
        if isinstance(self.sender_number, Unset):
            sender_number = UNSET
        else:
            sender_number = self.sender_number

        police_reference: None | str | Unset
        if isinstance(self.police_reference, Unset):
            police_reference = UNSET
        else:
            police_reference = self.police_reference

        police_station: None | str | Unset
        if isinstance(self.police_station, Unset):
            police_station = UNSET
        else:
            police_station = self.police_station

        officer_name: None | str | Unset
        if isinstance(self.officer_name, Unset):
            officer_name = UNSET
        else:
            officer_name = self.officer_name

        officer_contact: None | str | Unset
        if isinstance(self.officer_contact, Unset):
            officer_contact = UNSET
        else:
            officer_contact = self.officer_contact


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "number": number,
            "times": times,
            "detail": detail,
        })
        if sender_number is not UNSET:
            field_dict["senderNumber"] = sender_number
        if police_reference is not UNSET:
            field_dict["policeReference"] = police_reference
        if police_station is not UNSET:
            field_dict["policeStation"] = police_station
        if officer_name is not UNSET:
            field_dict["officerName"] = officer_name
        if officer_contact is not UNSET:
            field_dict["officerContact"] = officer_contact

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user = d.pop("endUser")

        number = d.pop("number")

        times = d.pop("times")

        detail = d.pop("detail")

        def _parse_sender_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_number = _parse_sender_number(d.pop("senderNumber", UNSET))


        def _parse_police_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        police_reference = _parse_police_reference(d.pop("policeReference", UNSET))


        def _parse_police_station(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        police_station = _parse_police_station(d.pop("policeStation", UNSET))


        def _parse_officer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        officer_name = _parse_officer_name(d.pop("officerName", UNSET))


        def _parse_officer_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        officer_contact = _parse_officer_contact(d.pop("officerContact", UNSET))


        create_life_threatening_report_body = cls(
            end_user=end_user,
            number=number,
            times=times,
            detail=detail,
            sender_number=sender_number,
            police_reference=police_reference,
            police_station=police_station,
            officer_name=officer_name,
            officer_contact=officer_contact,
        )


        create_life_threatening_report_body.additional_properties = d
        return create_life_threatening_report_body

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
