from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateEndUserDepositBody")



@_attrs_define
class CreateEndUserDepositBody:
    """ 
        Attributes:
            assessment_id (UUID): The credit assessment it is based on.
            amount (str): Dollars. Example: 200.00.
            forfeiture_terms (str):
            forfeiture_agreed_on (datetime.date):  Example: 2026-08-31.
            repayment_advice (str):
            repayment_advised_on (datetime.date):  Example: 2026-08-31.
            received_on (datetime.date):  Example: 2026-08-31.
            assignment_id (None | Unset | UUID): The service it is for, from `GET /end-users/{endUser}/services`. Leave it
                out for a service not connected yet.
     """

    assessment_id: UUID
    amount: str
    forfeiture_terms: str
    forfeiture_agreed_on: datetime.date
    repayment_advice: str
    repayment_advised_on: datetime.date
    received_on: datetime.date
    assignment_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        assessment_id = str(self.assessment_id)

        amount = self.amount

        forfeiture_terms = self.forfeiture_terms

        forfeiture_agreed_on = self.forfeiture_agreed_on.isoformat()

        repayment_advice = self.repayment_advice

        repayment_advised_on = self.repayment_advised_on.isoformat()

        received_on = self.received_on.isoformat()

        assignment_id: None | str | Unset
        if isinstance(self.assignment_id, Unset):
            assignment_id = UNSET
        elif isinstance(self.assignment_id, UUID):
            assignment_id = str(self.assignment_id)
        else:
            assignment_id = self.assignment_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "assessmentId": assessment_id,
            "amount": amount,
            "forfeitureTerms": forfeiture_terms,
            "forfeitureAgreedOn": forfeiture_agreed_on,
            "repaymentAdvice": repayment_advice,
            "repaymentAdvisedOn": repayment_advised_on,
            "receivedOn": received_on,
        })
        if assignment_id is not UNSET:
            field_dict["assignmentId"] = assignment_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assessment_id = UUID(d.pop("assessmentId"))




        amount = d.pop("amount")

        forfeiture_terms = d.pop("forfeitureTerms")

        forfeiture_agreed_on = datetime.date.fromisoformat(d.pop("forfeitureAgreedOn"))




        repayment_advice = d.pop("repaymentAdvice")

        repayment_advised_on = datetime.date.fromisoformat(d.pop("repaymentAdvisedOn"))




        received_on = datetime.date.fromisoformat(d.pop("receivedOn"))




        def _parse_assignment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignment_id_type_0 = UUID(data)



                return assignment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignment_id = _parse_assignment_id(d.pop("assignmentId", UNSET))


        create_end_user_deposit_body = cls(
            assessment_id=assessment_id,
            amount=amount,
            forfeiture_terms=forfeiture_terms,
            forfeiture_agreed_on=forfeiture_agreed_on,
            repayment_advice=repayment_advice,
            repayment_advised_on=repayment_advised_on,
            received_on=received_on,
            assignment_id=assignment_id,
        )


        create_end_user_deposit_body.additional_properties = d
        return create_end_user_deposit_body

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
