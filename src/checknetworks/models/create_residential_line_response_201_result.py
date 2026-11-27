from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.residential_line_plan import check_residential_line_plan
from ..models.residential_line_plan import ResidentialLinePlan
from ..models.residential_line_status import check_residential_line_status
from ..models.residential_line_status import ResidentialLineStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateResidentialLineResponse201Result")



@_attrs_define
class CreateResidentialLineResponse201Result:
    """ 
        Attributes:
            name (str): A friendly name for the line. Example: Smith Home Line.
            username (str): The line's SIP username, which its phone registers with. It is the line's identifier. Every
                `/residential-lines/{username}` endpoint addresses the line by this value. Call records and numbers name it in
                their `trunk` field with `trunkType: residentialLine`. Example: r800321-3fa9c1.
            plan (ResidentialLinePlan): The line's plan. `payg` meters calls. `ultimate` includes Australian calls to
                landlines and mobiles, for a higher monthly price.
            status (ResidentialLineStatus): The line's status. A suspended line makes and receives no calls, except 000 and
                an emergency callback within the hour.
            numbers (list[str]): The line's live numbers, E.164 digits without the `+`.
            awaiting_number (bool): True while the line has no live number. It bills from the day it is ordered, but it
                cannot make or receive calls until its number is ordered. The portal's Residential Lines list shows this as
                Awaiting Number.
            sip_domain (None | str | Unset): The SIP domain the line's phone registers to. Example: res.checknetworks.tel.
            end_user (None | str | Unset): The end user this line is for, by its public number. Null for a line that is your
                own. Example: 100042.
            numbers_routed_here (list[str] | Unset): The numbers in `numbers` whose route sends calls to this line. A number
                can be on the line, and billed there, while it is routed somewhere else. If this is empty while `numbers` is
                not, no call reaches the line.
            default_caller_id (None | str | Unset): The number the line presents on outbound calls. We set it to the line's
                own number when that number lands on the line. Null until then.
            created_at (datetime.datetime | None | Unset):
            sip_password (str | Unset): The line's SIP password. Shown only in this response.
            emergency_address_id (UUID | Unset): The address sent, to order the line's number against.
     """

    name: str
    username: str
    plan: ResidentialLinePlan
    status: ResidentialLineStatus
    numbers: list[str]
    awaiting_number: bool
    sip_domain: None | str | Unset = UNSET
    end_user: None | str | Unset = UNSET
    numbers_routed_here: list[str] | Unset = UNSET
    default_caller_id: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    sip_password: str | Unset = UNSET
    emergency_address_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        username = self.username

        plan: str = self.plan

        status: str = self.status

        numbers = self.numbers



        awaiting_number = self.awaiting_number

        sip_domain: None | str | Unset
        if isinstance(self.sip_domain, Unset):
            sip_domain = UNSET
        else:
            sip_domain = self.sip_domain

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        numbers_routed_here: list[str] | Unset = UNSET
        if not isinstance(self.numbers_routed_here, Unset):
            numbers_routed_here = self.numbers_routed_here



        default_caller_id: None | str | Unset
        if isinstance(self.default_caller_id, Unset):
            default_caller_id = UNSET
        else:
            default_caller_id = self.default_caller_id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        sip_password = self.sip_password

        emergency_address_id: str | Unset = UNSET
        if not isinstance(self.emergency_address_id, Unset):
            emergency_address_id = str(self.emergency_address_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "username": username,
            "plan": plan,
            "status": status,
            "numbers": numbers,
            "awaitingNumber": awaiting_number,
        })
        if sip_domain is not UNSET:
            field_dict["sipDomain"] = sip_domain
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if numbers_routed_here is not UNSET:
            field_dict["numbersRoutedHere"] = numbers_routed_here
        if default_caller_id is not UNSET:
            field_dict["defaultCallerId"] = default_caller_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if sip_password is not UNSET:
            field_dict["sipPassword"] = sip_password
        if emergency_address_id is not UNSET:
            field_dict["emergencyAddressId"] = emergency_address_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        username = d.pop("username")

        plan = check_residential_line_plan(d.pop("plan"))




        status = check_residential_line_status(d.pop("status"))




        numbers = cast(list[str], d.pop("numbers"))


        awaiting_number = d.pop("awaitingNumber")

        def _parse_sip_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sip_domain = _parse_sip_domain(d.pop("sipDomain", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        numbers_routed_here = cast(list[str], d.pop("numbersRoutedHere", UNSET))


        def _parse_default_caller_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_caller_id = _parse_default_caller_id(d.pop("defaultCallerId", UNSET))


        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        sip_password = d.pop("sipPassword", UNSET)

        _emergency_address_id = d.pop("emergencyAddressId", UNSET)
        emergency_address_id: UUID | Unset
        if isinstance(_emergency_address_id,  Unset):
            emergency_address_id = UNSET
        else:
            emergency_address_id = UUID(_emergency_address_id)




        create_residential_line_response_201_result = cls(
            name=name,
            username=username,
            plan=plan,
            status=status,
            numbers=numbers,
            awaiting_number=awaiting_number,
            sip_domain=sip_domain,
            end_user=end_user,
            numbers_routed_here=numbers_routed_here,
            default_caller_id=default_caller_id,
            created_at=created_at,
            sip_password=sip_password,
            emergency_address_id=emergency_address_id,
        )


        create_residential_line_response_201_result.additional_properties = d
        return create_residential_line_response_201_result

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
