from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_unwelcome_case_body_pattern import check_create_unwelcome_case_body_pattern
from ..models.create_unwelcome_case_body_pattern import CreateUnwelcomeCaseBodyPattern
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateUnwelcomeCaseBody")



@_attrs_define
class CreateUnwelcomeCaseBody:
    """ 
        Attributes:
            end_user (str): The number of the end user who complained. Example: 820412.
            number (str): Their number that gets the calls or messages. Example: +61730000001.
            pattern (CreateUnwelcomeCaseBodyPattern): How often they come. The code covers a pattern, not one call.
            times (str): The dates and times, as the end user gave them. The warning letters quote this. Example: 21
                December 9.14 pm, 22 December 6.02 am and 11.47 pm.
            detail (str): What the end user told you.
            latest_at (datetime.datetime): When the most recent one came. It must be in the 30 days before the complaint.
            sender_number (None | str | Unset): The number they come from. Leave it out when it is not shown. Example:
                +61730000002.
            received_at (datetime.datetime | Unset): When they told you. Now, if you leave it out.
            family_violence (bool | Unset):  Default: False.
            consent_to_disclose (bool | None | Unset): Whether they agree to their number being given to the sender and the
                sender's provider. Leave it out if you haven't asked.
            police_reference (None | str | Unset):
            police_station (None | str | Unset): The police station or department that has the report. Example: Fortitude
                Valley Police Station.
            officer_name (None | str | Unset): The police officer's name. Example: Senior Constable A. Person.
            officer_contact (None | str | Unset): The police officer's phone number or email. Example: 07 3000 0009.
     """

    end_user: str
    number: str
    pattern: CreateUnwelcomeCaseBodyPattern
    times: str
    detail: str
    latest_at: datetime.datetime
    sender_number: None | str | Unset = UNSET
    received_at: datetime.datetime | Unset = UNSET
    family_violence: bool | Unset = False
    consent_to_disclose: bool | None | Unset = UNSET
    police_reference: None | str | Unset = UNSET
    police_station: None | str | Unset = UNSET
    officer_name: None | str | Unset = UNSET
    officer_contact: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        number = self.number

        pattern: str = self.pattern

        times = self.times

        detail = self.detail

        latest_at = self.latest_at.isoformat()

        sender_number: None | str | Unset
        if isinstance(self.sender_number, Unset):
            sender_number = UNSET
        else:
            sender_number = self.sender_number

        received_at: str | Unset = UNSET
        if not isinstance(self.received_at, Unset):
            received_at = self.received_at.isoformat()

        family_violence = self.family_violence

        consent_to_disclose: bool | None | Unset
        if isinstance(self.consent_to_disclose, Unset):
            consent_to_disclose = UNSET
        else:
            consent_to_disclose = self.consent_to_disclose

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
            "pattern": pattern,
            "times": times,
            "detail": detail,
            "latestAt": latest_at,
        })
        if sender_number is not UNSET:
            field_dict["senderNumber"] = sender_number
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
        if family_violence is not UNSET:
            field_dict["familyViolence"] = family_violence
        if consent_to_disclose is not UNSET:
            field_dict["consentToDisclose"] = consent_to_disclose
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

        pattern = check_create_unwelcome_case_body_pattern(d.pop("pattern"))




        times = d.pop("times")

        detail = d.pop("detail")

        latest_at = datetime.datetime.fromisoformat(d.pop("latestAt"))




        def _parse_sender_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_number = _parse_sender_number(d.pop("senderNumber", UNSET))


        _received_at = d.pop("receivedAt", UNSET)
        received_at: datetime.datetime | Unset
        if isinstance(_received_at,  Unset):
            received_at = UNSET
        else:
            received_at = datetime.datetime.fromisoformat(_received_at)




        family_violence = d.pop("familyViolence", UNSET)

        def _parse_consent_to_disclose(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        consent_to_disclose = _parse_consent_to_disclose(d.pop("consentToDisclose", UNSET))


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


        create_unwelcome_case_body = cls(
            end_user=end_user,
            number=number,
            pattern=pattern,
            times=times,
            detail=detail,
            latest_at=latest_at,
            sender_number=sender_number,
            received_at=received_at,
            family_violence=family_violence,
            consent_to_disclose=consent_to_disclose,
            police_reference=police_reference,
            police_station=police_station,
            officer_name=officer_name,
            officer_contact=officer_contact,
        )


        create_unwelcome_case_body.additional_properties = d
        return create_unwelcome_case_body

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
