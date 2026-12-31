from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.unwelcome_case_next_step import check_unwelcome_case_next_step
from ..models.unwelcome_case_next_step import UnwelcomeCaseNextStep
from ..models.unwelcome_case_pattern_type_1 import check_unwelcome_case_pattern_type_1
from ..models.unwelcome_case_pattern_type_1 import UnwelcomeCasePatternType1
from ..models.unwelcome_case_pattern_type_2_type_1 import check_unwelcome_case_pattern_type_2_type_1
from ..models.unwelcome_case_pattern_type_2_type_1 import UnwelcomeCasePatternType2Type1
from ..models.unwelcome_case_pattern_type_3_type_1 import check_unwelcome_case_pattern_type_3_type_1
from ..models.unwelcome_case_pattern_type_3_type_1 import UnwelcomeCasePatternType3Type1
from ..models.unwelcome_case_status import check_unwelcome_case_status
from ..models.unwelcome_case_status import UnwelcomeCaseStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.unwelcome_case_entry import UnwelcomeCaseEntry





T = TypeVar("T", bound="UnwelcomeCase")



@_attrs_define
class UnwelcomeCase:
    """ One end user's complaints about unwelcome calls or messages from one
    sender, under the industry code C525. It gives personal details of the end
    user and of the sender, and may be about family violence.

        Attributes:
            id (UUID): The case's public id.
            reference (str): What the portal and the letters call the case. Example: UC-1042.
            status (UnwelcomeCaseStatus):
            end_user (None | str): The number of the end user who complained. Null once they are removed. Example: 820412.
            number (str): Their number that gets the calls or messages. Example: 61730000001.
            sender_number (None | str): The number they come from. Null when it is not shown. Example: 61730000002.
            sender_end_user (None | str): The sender's end user number, when the sender is another of your end users. Null
                means that its own provider must act, so pass the case to us.
            pattern (None | UnwelcomeCasePatternType1 | UnwelcomeCasePatternType2Type1 | UnwelcomeCasePatternType3Type1):
                How often they come, in the code's words. Null only on a report that someone's life is threatened.
            life_threatening (bool): Whether someone's life was reported to be threatened.
            family_violence (bool): Whether it is family violence. There is then one warning, not two.
            consent_to_disclose (bool | None): Whether your end user agrees to their number being given to the sender and
                the sender's provider. Null until you record it. Without it, no letter can go to the sender.
            next_step (UnwelcomeCaseNextStep): What the code asks for next.
            received_at (datetime.datetime):
            last_complaint_at (datetime.datetime):
            acknowledge_due_at (datetime.datetime): One business day after the complaint not yet acknowledged.
            police_reference (None | str | Unset):
            police_station (None | str | Unset): The police station or department that has the report.
            officer_name (None | str | Unset): The police officer's name.
            officer_contact (None | str | Unset): The police officer's phone number or email.
            next_step_due_at (datetime.datetime | None | Unset): When the next step is due, where the code sets a time.
            acknowledged_at (datetime.datetime | None | Unset):
            first_warning_at (datetime.datetime | None | Unset):
            second_warning_at (datetime.datetime | None | Unset):
            suspended_at (datetime.datetime | None | Unset):
            undertaking_due_at (datetime.datetime | None | Unset): Ten business days after the suspension. With no
                undertaking by then, the code requires you to disconnect the sender.
            undertaking_at (datetime.datetime | None | Unset):
            disconnected_at (datetime.datetime | None | Unset): When the disconnection notice went.
            escalated_at (datetime.datetime | None | Unset): When you passed the case to us.
            ticket (None | str | Unset): The reference of the ticket it was passed to us on.
            closed_at (datetime.datetime | None | Unset):
            entries (list[UnwelcomeCaseEntry] | Unset): What happened, oldest first. Left out of the list.
     """

    id: UUID
    reference: str
    status: UnwelcomeCaseStatus
    end_user: None | str
    number: str
    sender_number: None | str
    sender_end_user: None | str
    pattern: None | UnwelcomeCasePatternType1 | UnwelcomeCasePatternType2Type1 | UnwelcomeCasePatternType3Type1
    life_threatening: bool
    family_violence: bool
    consent_to_disclose: bool | None
    next_step: UnwelcomeCaseNextStep
    received_at: datetime.datetime
    last_complaint_at: datetime.datetime
    acknowledge_due_at: datetime.datetime
    police_reference: None | str | Unset = UNSET
    police_station: None | str | Unset = UNSET
    officer_name: None | str | Unset = UNSET
    officer_contact: None | str | Unset = UNSET
    next_step_due_at: datetime.datetime | None | Unset = UNSET
    acknowledged_at: datetime.datetime | None | Unset = UNSET
    first_warning_at: datetime.datetime | None | Unset = UNSET
    second_warning_at: datetime.datetime | None | Unset = UNSET
    suspended_at: datetime.datetime | None | Unset = UNSET
    undertaking_due_at: datetime.datetime | None | Unset = UNSET
    undertaking_at: datetime.datetime | None | Unset = UNSET
    disconnected_at: datetime.datetime | None | Unset = UNSET
    escalated_at: datetime.datetime | None | Unset = UNSET
    ticket: None | str | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    entries: list[UnwelcomeCaseEntry] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.unwelcome_case_entry import UnwelcomeCaseEntry # noqa: PLC0415
        id = str(self.id)

        reference = self.reference

        status: str = self.status

        end_user: None | str
        end_user = self.end_user

        number = self.number

        sender_number: None | str
        sender_number = self.sender_number

        sender_end_user: None | str
        sender_end_user = self.sender_end_user

        pattern: None | str
        if isinstance(self.pattern, str):
            pattern = self.pattern
        elif isinstance(self.pattern, str):
            pattern = self.pattern
        elif isinstance(self.pattern, str):
            pattern = self.pattern
        else:
            pattern = self.pattern

        life_threatening = self.life_threatening

        family_violence = self.family_violence

        consent_to_disclose: bool | None
        consent_to_disclose = self.consent_to_disclose

        next_step: str = self.next_step

        received_at = self.received_at.isoformat()

        last_complaint_at = self.last_complaint_at.isoformat()

        acknowledge_due_at = self.acknowledge_due_at.isoformat()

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

        next_step_due_at: None | str | Unset
        if isinstance(self.next_step_due_at, Unset):
            next_step_due_at = UNSET
        elif isinstance(self.next_step_due_at, datetime.datetime):
            next_step_due_at = self.next_step_due_at.isoformat()
        else:
            next_step_due_at = self.next_step_due_at

        acknowledged_at: None | str | Unset
        if isinstance(self.acknowledged_at, Unset):
            acknowledged_at = UNSET
        elif isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        first_warning_at: None | str | Unset
        if isinstance(self.first_warning_at, Unset):
            first_warning_at = UNSET
        elif isinstance(self.first_warning_at, datetime.datetime):
            first_warning_at = self.first_warning_at.isoformat()
        else:
            first_warning_at = self.first_warning_at

        second_warning_at: None | str | Unset
        if isinstance(self.second_warning_at, Unset):
            second_warning_at = UNSET
        elif isinstance(self.second_warning_at, datetime.datetime):
            second_warning_at = self.second_warning_at.isoformat()
        else:
            second_warning_at = self.second_warning_at

        suspended_at: None | str | Unset
        if isinstance(self.suspended_at, Unset):
            suspended_at = UNSET
        elif isinstance(self.suspended_at, datetime.datetime):
            suspended_at = self.suspended_at.isoformat()
        else:
            suspended_at = self.suspended_at

        undertaking_due_at: None | str | Unset
        if isinstance(self.undertaking_due_at, Unset):
            undertaking_due_at = UNSET
        elif isinstance(self.undertaking_due_at, datetime.datetime):
            undertaking_due_at = self.undertaking_due_at.isoformat()
        else:
            undertaking_due_at = self.undertaking_due_at

        undertaking_at: None | str | Unset
        if isinstance(self.undertaking_at, Unset):
            undertaking_at = UNSET
        elif isinstance(self.undertaking_at, datetime.datetime):
            undertaking_at = self.undertaking_at.isoformat()
        else:
            undertaking_at = self.undertaking_at

        disconnected_at: None | str | Unset
        if isinstance(self.disconnected_at, Unset):
            disconnected_at = UNSET
        elif isinstance(self.disconnected_at, datetime.datetime):
            disconnected_at = self.disconnected_at.isoformat()
        else:
            disconnected_at = self.disconnected_at

        escalated_at: None | str | Unset
        if isinstance(self.escalated_at, Unset):
            escalated_at = UNSET
        elif isinstance(self.escalated_at, datetime.datetime):
            escalated_at = self.escalated_at.isoformat()
        else:
            escalated_at = self.escalated_at

        ticket: None | str | Unset
        if isinstance(self.ticket, Unset):
            ticket = UNSET
        else:
            ticket = self.ticket

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = entries_item_data.to_dict()
                entries.append(entries_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "reference": reference,
            "status": status,
            "endUser": end_user,
            "number": number,
            "senderNumber": sender_number,
            "senderEndUser": sender_end_user,
            "pattern": pattern,
            "lifeThreatening": life_threatening,
            "familyViolence": family_violence,
            "consentToDisclose": consent_to_disclose,
            "nextStep": next_step,
            "receivedAt": received_at,
            "lastComplaintAt": last_complaint_at,
            "acknowledgeDueAt": acknowledge_due_at,
        })
        if police_reference is not UNSET:
            field_dict["policeReference"] = police_reference
        if police_station is not UNSET:
            field_dict["policeStation"] = police_station
        if officer_name is not UNSET:
            field_dict["officerName"] = officer_name
        if officer_contact is not UNSET:
            field_dict["officerContact"] = officer_contact
        if next_step_due_at is not UNSET:
            field_dict["nextStepDueAt"] = next_step_due_at
        if acknowledged_at is not UNSET:
            field_dict["acknowledgedAt"] = acknowledged_at
        if first_warning_at is not UNSET:
            field_dict["firstWarningAt"] = first_warning_at
        if second_warning_at is not UNSET:
            field_dict["secondWarningAt"] = second_warning_at
        if suspended_at is not UNSET:
            field_dict["suspendedAt"] = suspended_at
        if undertaking_due_at is not UNSET:
            field_dict["undertakingDueAt"] = undertaking_due_at
        if undertaking_at is not UNSET:
            field_dict["undertakingAt"] = undertaking_at
        if disconnected_at is not UNSET:
            field_dict["disconnectedAt"] = disconnected_at
        if escalated_at is not UNSET:
            field_dict["escalatedAt"] = escalated_at
        if ticket is not UNSET:
            field_dict["ticket"] = ticket
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if entries is not UNSET:
            field_dict["entries"] = entries

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.unwelcome_case_entry import UnwelcomeCaseEntry # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        reference = d.pop("reference")

        status = check_unwelcome_case_status(d.pop("status"))




        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        number = d.pop("number")

        def _parse_sender_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sender_number = _parse_sender_number(d.pop("senderNumber"))


        def _parse_sender_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sender_end_user = _parse_sender_end_user(d.pop("senderEndUser"))


        def _parse_pattern(data: object) -> None | UnwelcomeCasePatternType1 | UnwelcomeCasePatternType2Type1 | UnwelcomeCasePatternType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pattern_type_1 = check_unwelcome_case_pattern_type_1(data)



                return pattern_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pattern_type_2_type_1 = check_unwelcome_case_pattern_type_2_type_1(data)



                return pattern_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pattern_type_3_type_1 = check_unwelcome_case_pattern_type_3_type_1(data)



                return pattern_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UnwelcomeCasePatternType1 | UnwelcomeCasePatternType2Type1 | UnwelcomeCasePatternType3Type1, data)

        pattern = _parse_pattern(d.pop("pattern"))


        life_threatening = d.pop("lifeThreatening")

        family_violence = d.pop("familyViolence")

        def _parse_consent_to_disclose(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        consent_to_disclose = _parse_consent_to_disclose(d.pop("consentToDisclose"))


        next_step = check_unwelcome_case_next_step(d.pop("nextStep"))




        received_at = datetime.datetime.fromisoformat(d.pop("receivedAt"))




        last_complaint_at = datetime.datetime.fromisoformat(d.pop("lastComplaintAt"))




        acknowledge_due_at = datetime.datetime.fromisoformat(d.pop("acknowledgeDueAt"))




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


        def _parse_next_step_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_step_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return next_step_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_step_due_at = _parse_next_step_due_at(d.pop("nextStepDueAt", UNSET))


        def _parse_acknowledged_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)



                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledgedAt", UNSET))


        def _parse_first_warning_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_warning_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_warning_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_warning_at = _parse_first_warning_at(d.pop("firstWarningAt", UNSET))


        def _parse_second_warning_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                second_warning_at_type_0 = datetime.datetime.fromisoformat(data)



                return second_warning_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        second_warning_at = _parse_second_warning_at(d.pop("secondWarningAt", UNSET))


        def _parse_suspended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                suspended_at_type_0 = datetime.datetime.fromisoformat(data)



                return suspended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        suspended_at = _parse_suspended_at(d.pop("suspendedAt", UNSET))


        def _parse_undertaking_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                undertaking_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return undertaking_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        undertaking_due_at = _parse_undertaking_due_at(d.pop("undertakingDueAt", UNSET))


        def _parse_undertaking_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                undertaking_at_type_0 = datetime.datetime.fromisoformat(data)



                return undertaking_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        undertaking_at = _parse_undertaking_at(d.pop("undertakingAt", UNSET))


        def _parse_disconnected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnected_at_type_0 = datetime.datetime.fromisoformat(data)



                return disconnected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        disconnected_at = _parse_disconnected_at(d.pop("disconnectedAt", UNSET))


        def _parse_escalated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                escalated_at_type_0 = datetime.datetime.fromisoformat(data)



                return escalated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        escalated_at = _parse_escalated_at(d.pop("escalatedAt", UNSET))


        def _parse_ticket(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket = _parse_ticket(d.pop("ticket", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        _entries = d.pop("entries", UNSET)
        entries: list[UnwelcomeCaseEntry] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = UnwelcomeCaseEntry.from_dict(entries_item_data)



                entries.append(entries_item)


        unwelcome_case = cls(
            id=id,
            reference=reference,
            status=status,
            end_user=end_user,
            number=number,
            sender_number=sender_number,
            sender_end_user=sender_end_user,
            pattern=pattern,
            life_threatening=life_threatening,
            family_violence=family_violence,
            consent_to_disclose=consent_to_disclose,
            next_step=next_step,
            received_at=received_at,
            last_complaint_at=last_complaint_at,
            acknowledge_due_at=acknowledge_due_at,
            police_reference=police_reference,
            police_station=police_station,
            officer_name=officer_name,
            officer_contact=officer_contact,
            next_step_due_at=next_step_due_at,
            acknowledged_at=acknowledged_at,
            first_warning_at=first_warning_at,
            second_warning_at=second_warning_at,
            suspended_at=suspended_at,
            undertaking_due_at=undertaking_due_at,
            undertaking_at=undertaking_at,
            disconnected_at=disconnected_at,
            escalated_at=escalated_at,
            ticket=ticket,
            closed_at=closed_at,
            entries=entries,
        )


        unwelcome_case.additional_properties = d
        return unwelcome_case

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
