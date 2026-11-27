from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hardship_case_status import check_hardship_case_status
from ..models.hardship_case_status import HardshipCaseStatus
from ..models.hardship_case_type import check_hardship_case_type
from ..models.hardship_case_type import HardshipCaseType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="HardshipCase")



@_attrs_define
class HardshipCase:
    """ An end user's financial hardship case. It is an arrangement in force, or an application under assessment. Money is a
    decimal dollar string.

        Attributes:
            id (UUID): The case's public id, as `/end-users/{endUser}/hardship/{caseId}` takes it.
            type_ (HardshipCaseType):
            end_user (str):
            status (HardshipCaseStatus): `proposed` is an application under assessment. `active` is an arrangement in force.
            options (list[str]): The assistance agreed, from the options you offer at `/retail/hardship-options`.
            end_user_name (None | str | Unset):
            pause_autopay (bool | Unset): Whether automatic payments are paused while the case is open.
            opened_at (datetime.datetime | None | Unset):
            starts_on (datetime.date | None | Unset):
            review_on (datetime.date | None | Unset):
            ends_on (datetime.date | None | Unset):
            assessment_due_at (datetime.datetime | None | Unset): The deadline to assess an application. It counts business
                days on your calendar.
            assessed_at (datetime.datetime | None | Unset):
            closed_at (datetime.datetime | None | Unset):
            reason (None | str | Unset):
            notes (None | str | Unset):
            instalment_amount (None | str | Unset): On a payment plan, each instalment.
            instalment_count (int | None | Unset):
            relief_amount (None | str | Unset): Fee or debt relief agreed.
            currency (str | Unset):  Example: AUD.
     """

    id: UUID
    type_: HardshipCaseType
    end_user: str
    status: HardshipCaseStatus
    options: list[str]
    end_user_name: None | str | Unset = UNSET
    pause_autopay: bool | Unset = UNSET
    opened_at: datetime.datetime | None | Unset = UNSET
    starts_on: datetime.date | None | Unset = UNSET
    review_on: datetime.date | None | Unset = UNSET
    ends_on: datetime.date | None | Unset = UNSET
    assessment_due_at: datetime.datetime | None | Unset = UNSET
    assessed_at: datetime.datetime | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    instalment_amount: None | str | Unset = UNSET
    instalment_count: int | None | Unset = UNSET
    relief_amount: None | str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_: str = self.type_

        end_user = self.end_user

        status: str = self.status

        options = self.options



        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        pause_autopay = self.pause_autopay

        opened_at: None | str | Unset
        if isinstance(self.opened_at, Unset):
            opened_at = UNSET
        elif isinstance(self.opened_at, datetime.datetime):
            opened_at = self.opened_at.isoformat()
        else:
            opened_at = self.opened_at

        starts_on: None | str | Unset
        if isinstance(self.starts_on, Unset):
            starts_on = UNSET
        elif isinstance(self.starts_on, datetime.date):
            starts_on = self.starts_on.isoformat()
        else:
            starts_on = self.starts_on

        review_on: None | str | Unset
        if isinstance(self.review_on, Unset):
            review_on = UNSET
        elif isinstance(self.review_on, datetime.date):
            review_on = self.review_on.isoformat()
        else:
            review_on = self.review_on

        ends_on: None | str | Unset
        if isinstance(self.ends_on, Unset):
            ends_on = UNSET
        elif isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        assessment_due_at: None | str | Unset
        if isinstance(self.assessment_due_at, Unset):
            assessment_due_at = UNSET
        elif isinstance(self.assessment_due_at, datetime.datetime):
            assessment_due_at = self.assessment_due_at.isoformat()
        else:
            assessment_due_at = self.assessment_due_at

        assessed_at: None | str | Unset
        if isinstance(self.assessed_at, Unset):
            assessed_at = UNSET
        elif isinstance(self.assessed_at, datetime.datetime):
            assessed_at = self.assessed_at.isoformat()
        else:
            assessed_at = self.assessed_at

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        instalment_amount: None | str | Unset
        if isinstance(self.instalment_amount, Unset):
            instalment_amount = UNSET
        else:
            instalment_amount = self.instalment_amount

        instalment_count: int | None | Unset
        if isinstance(self.instalment_count, Unset):
            instalment_count = UNSET
        else:
            instalment_count = self.instalment_count

        relief_amount: None | str | Unset
        if isinstance(self.relief_amount, Unset):
            relief_amount = UNSET
        else:
            relief_amount = self.relief_amount

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "endUser": end_user,
            "status": status,
            "options": options,
        })
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if pause_autopay is not UNSET:
            field_dict["pauseAutopay"] = pause_autopay
        if opened_at is not UNSET:
            field_dict["openedAt"] = opened_at
        if starts_on is not UNSET:
            field_dict["startsOn"] = starts_on
        if review_on is not UNSET:
            field_dict["reviewOn"] = review_on
        if ends_on is not UNSET:
            field_dict["endsOn"] = ends_on
        if assessment_due_at is not UNSET:
            field_dict["assessmentDueAt"] = assessment_due_at
        if assessed_at is not UNSET:
            field_dict["assessedAt"] = assessed_at
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if notes is not UNSET:
            field_dict["notes"] = notes
        if instalment_amount is not UNSET:
            field_dict["instalmentAmount"] = instalment_amount
        if instalment_count is not UNSET:
            field_dict["instalmentCount"] = instalment_count
        if relief_amount is not UNSET:
            field_dict["reliefAmount"] = relief_amount
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        type_ = check_hardship_case_type(d.pop("type"))




        end_user = d.pop("endUser")

        status = check_hardship_case_status(d.pop("status"))




        options = cast(list[str], d.pop("options"))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        pause_autopay = d.pop("pauseAutopay", UNSET)

        def _parse_opened_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opened_at_type_0 = datetime.datetime.fromisoformat(data)



                return opened_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        opened_at = _parse_opened_at(d.pop("openedAt", UNSET))


        def _parse_starts_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                starts_on_type_0 = datetime.date.fromisoformat(data)



                return starts_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        starts_on = _parse_starts_on(d.pop("startsOn", UNSET))


        def _parse_review_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_on_type_0 = datetime.date.fromisoformat(data)



                return review_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        review_on = _parse_review_on(d.pop("reviewOn", UNSET))


        def _parse_ends_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        ends_on = _parse_ends_on(d.pop("endsOn", UNSET))


        def _parse_assessment_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessment_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assessment_due_at = _parse_assessment_due_at(d.pop("assessmentDueAt", UNSET))


        def _parse_assessed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessed_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        assessed_at = _parse_assessed_at(d.pop("assessedAt", UNSET))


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


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_instalment_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instalment_amount = _parse_instalment_amount(d.pop("instalmentAmount", UNSET))


        def _parse_instalment_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instalment_count = _parse_instalment_count(d.pop("instalmentCount", UNSET))


        def _parse_relief_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relief_amount = _parse_relief_amount(d.pop("reliefAmount", UNSET))


        currency = d.pop("currency", UNSET)

        hardship_case = cls(
            id=id,
            type_=type_,
            end_user=end_user,
            status=status,
            options=options,
            end_user_name=end_user_name,
            pause_autopay=pause_autopay,
            opened_at=opened_at,
            starts_on=starts_on,
            review_on=review_on,
            ends_on=ends_on,
            assessment_due_at=assessment_due_at,
            assessed_at=assessed_at,
            closed_at=closed_at,
            reason=reason,
            notes=notes,
            instalment_amount=instalment_amount,
            instalment_count=instalment_count,
            relief_amount=relief_amount,
            currency=currency,
        )


        hardship_case.additional_properties = d
        return hardship_case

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
