from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_deposit_amount_corrections_item import EndUserDepositAmountCorrectionsItem
  from ..models.end_user_record_file import EndUserRecordFile





T = TypeVar("T", bound="EndUserDeposit")



@_attrs_define
class EndUserDeposit:
    """ A security deposit you hold from an end user. You hold the money; this is the record.

        Attributes:
            id (UUID):  Example: 9a4d1f60-3c7e-4b82-a5d8-6e0c2b7f9135.
            assessment_id (None | UUID): The credit assessment it is based on.
            assignment_id (None | UUID): The service it is for. Null until you name one.
            amount (str):  Example: 200.00.
            used (str):  Example: 0.00.
            remaining (str):  Example: 200.00.
            forfeiture_terms (str): When they agreed you may keep some or all of it.
            forfeiture_agreed_on (datetime.date):
            repayment_advice (str): What you told them in writing about repayment, interest and the account it goes to.
            repayment_advised_on (datetime.date):
            received_on (datetime.date):
            use_notice_on (datetime.date | None): The day you gave notice of the next use. Null once that use is recorded.
            usable_from (datetime.date | None): The first day you can use it, 5 working days after the notice.
            last_used_on (datetime.date | None):
            terms_met_on (datetime.date | None):
            repayment_due_on (datetime.date | None): The day what is left must be repaid by, 5 working days after its terms
                are met or its service ends. Null before then, and once repaid.
            repaid_on (datetime.date | None):
            repaid (None | str): What you repaid, with any interest.
            amount_corrections (list[EndUserDepositAmountCorrectionsItem]): Each time you corrected an amount typed wrongly,
                oldest first.
            files (list[EndUserRecordFile]):
            created_at (datetime.datetime | None):
     """

    id: UUID
    assessment_id: None | UUID
    assignment_id: None | UUID
    amount: str
    used: str
    remaining: str
    forfeiture_terms: str
    forfeiture_agreed_on: datetime.date
    repayment_advice: str
    repayment_advised_on: datetime.date
    received_on: datetime.date
    use_notice_on: datetime.date | None
    usable_from: datetime.date | None
    last_used_on: datetime.date | None
    terms_met_on: datetime.date | None
    repayment_due_on: datetime.date | None
    repaid_on: datetime.date | None
    repaid: None | str
    amount_corrections: list[EndUserDepositAmountCorrectionsItem]
    files: list[EndUserRecordFile]
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_deposit_amount_corrections_item import EndUserDepositAmountCorrectionsItem # noqa: PLC0415
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        id = str(self.id)

        assessment_id: None | str
        if isinstance(self.assessment_id, UUID):
            assessment_id = str(self.assessment_id)
        else:
            assessment_id = self.assessment_id

        assignment_id: None | str
        if isinstance(self.assignment_id, UUID):
            assignment_id = str(self.assignment_id)
        else:
            assignment_id = self.assignment_id

        amount = self.amount

        used = self.used

        remaining = self.remaining

        forfeiture_terms = self.forfeiture_terms

        forfeiture_agreed_on = self.forfeiture_agreed_on.isoformat()

        repayment_advice = self.repayment_advice

        repayment_advised_on = self.repayment_advised_on.isoformat()

        received_on = self.received_on.isoformat()

        use_notice_on: None | str
        if isinstance(self.use_notice_on, datetime.date):
            use_notice_on = self.use_notice_on.isoformat()
        else:
            use_notice_on = self.use_notice_on

        usable_from: None | str
        if isinstance(self.usable_from, datetime.date):
            usable_from = self.usable_from.isoformat()
        else:
            usable_from = self.usable_from

        last_used_on: None | str
        if isinstance(self.last_used_on, datetime.date):
            last_used_on = self.last_used_on.isoformat()
        else:
            last_used_on = self.last_used_on

        terms_met_on: None | str
        if isinstance(self.terms_met_on, datetime.date):
            terms_met_on = self.terms_met_on.isoformat()
        else:
            terms_met_on = self.terms_met_on

        repayment_due_on: None | str
        if isinstance(self.repayment_due_on, datetime.date):
            repayment_due_on = self.repayment_due_on.isoformat()
        else:
            repayment_due_on = self.repayment_due_on

        repaid_on: None | str
        if isinstance(self.repaid_on, datetime.date):
            repaid_on = self.repaid_on.isoformat()
        else:
            repaid_on = self.repaid_on

        repaid: None | str
        repaid = self.repaid

        amount_corrections = []
        for amount_corrections_item_data in self.amount_corrections:
            amount_corrections_item = amount_corrections_item_data.to_dict()
            amount_corrections.append(amount_corrections_item)



        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)



        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "assessmentId": assessment_id,
            "assignmentId": assignment_id,
            "amount": amount,
            "used": used,
            "remaining": remaining,
            "forfeitureTerms": forfeiture_terms,
            "forfeitureAgreedOn": forfeiture_agreed_on,
            "repaymentAdvice": repayment_advice,
            "repaymentAdvisedOn": repayment_advised_on,
            "receivedOn": received_on,
            "useNoticeOn": use_notice_on,
            "usableFrom": usable_from,
            "lastUsedOn": last_used_on,
            "termsMetOn": terms_met_on,
            "repaymentDueOn": repayment_due_on,
            "repaidOn": repaid_on,
            "repaid": repaid,
            "amountCorrections": amount_corrections,
            "files": files,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_deposit_amount_corrections_item import EndUserDepositAmountCorrectionsItem # noqa: PLC0415
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_assessment_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_id_type_0 = UUID(data)



                return assessment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        assessment_id = _parse_assessment_id(d.pop("assessmentId"))


        def _parse_assignment_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignment_id_type_0 = UUID(data)



                return assignment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        assignment_id = _parse_assignment_id(d.pop("assignmentId"))


        amount = d.pop("amount")

        used = d.pop("used")

        remaining = d.pop("remaining")

        forfeiture_terms = d.pop("forfeitureTerms")

        forfeiture_agreed_on = datetime.date.fromisoformat(d.pop("forfeitureAgreedOn"))




        repayment_advice = d.pop("repaymentAdvice")

        repayment_advised_on = datetime.date.fromisoformat(d.pop("repaymentAdvisedOn"))




        received_on = datetime.date.fromisoformat(d.pop("receivedOn"))




        def _parse_use_notice_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                use_notice_on_type_0 = datetime.date.fromisoformat(data)



                return use_notice_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        use_notice_on = _parse_use_notice_on(d.pop("useNoticeOn"))


        def _parse_usable_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                usable_from_type_0 = datetime.date.fromisoformat(data)



                return usable_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        usable_from = _parse_usable_from(d.pop("usableFrom"))


        def _parse_last_used_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_on_type_0 = datetime.date.fromisoformat(data)



                return last_used_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        last_used_on = _parse_last_used_on(d.pop("lastUsedOn"))


        def _parse_terms_met_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                terms_met_on_type_0 = datetime.date.fromisoformat(data)



                return terms_met_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        terms_met_on = _parse_terms_met_on(d.pop("termsMetOn"))


        def _parse_repayment_due_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repayment_due_on_type_0 = datetime.date.fromisoformat(data)



                return repayment_due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        repayment_due_on = _parse_repayment_due_on(d.pop("repaymentDueOn"))


        def _parse_repaid_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repaid_on_type_0 = datetime.date.fromisoformat(data)



                return repaid_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        repaid_on = _parse_repaid_on(d.pop("repaidOn"))


        def _parse_repaid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        repaid = _parse_repaid(d.pop("repaid"))


        amount_corrections = []
        _amount_corrections = d.pop("amountCorrections")
        for amount_corrections_item_data in (_amount_corrections):
            amount_corrections_item = EndUserDepositAmountCorrectionsItem.from_dict(amount_corrections_item_data)



            amount_corrections.append(amount_corrections_item)


        files = []
        _files = d.pop("files")
        for files_item_data in (_files):
            files_item = EndUserRecordFile.from_dict(files_item_data)



            files.append(files_item)


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        end_user_deposit = cls(
            id=id,
            assessment_id=assessment_id,
            assignment_id=assignment_id,
            amount=amount,
            used=used,
            remaining=remaining,
            forfeiture_terms=forfeiture_terms,
            forfeiture_agreed_on=forfeiture_agreed_on,
            repayment_advice=repayment_advice,
            repayment_advised_on=repayment_advised_on,
            received_on=received_on,
            use_notice_on=use_notice_on,
            usable_from=usable_from,
            last_used_on=last_used_on,
            terms_met_on=terms_met_on,
            repayment_due_on=repayment_due_on,
            repaid_on=repaid_on,
            repaid=repaid,
            amount_corrections=amount_corrections,
            files=files,
            created_at=created_at,
        )


        end_user_deposit.additional_properties = d
        return end_user_deposit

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
