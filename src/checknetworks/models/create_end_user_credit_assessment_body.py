from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_end_user_credit_assessment_body_customer import check_create_end_user_credit_assessment_body_customer
from ..models.create_end_user_credit_assessment_body_customer import CreateEndUserCreditAssessmentBodyCustomer
from ..models.create_end_user_credit_assessment_body_employment_type_1 import check_create_end_user_credit_assessment_body_employment_type_1
from ..models.create_end_user_credit_assessment_body_employment_type_1 import CreateEndUserCreditAssessmentBodyEmploymentType1
from ..models.create_end_user_credit_assessment_body_employment_type_2_type_1 import check_create_end_user_credit_assessment_body_employment_type_2_type_1
from ..models.create_end_user_credit_assessment_body_employment_type_2_type_1 import CreateEndUserCreditAssessmentBodyEmploymentType2Type1
from ..models.create_end_user_credit_assessment_body_employment_type_3_type_1 import check_create_end_user_credit_assessment_body_employment_type_3_type_1
from ..models.create_end_user_credit_assessment_body_employment_type_3_type_1 import CreateEndUserCreditAssessmentBodyEmploymentType3Type1
from ..models.create_end_user_credit_assessment_body_income_source_type_1 import check_create_end_user_credit_assessment_body_income_source_type_1
from ..models.create_end_user_credit_assessment_body_income_source_type_1 import CreateEndUserCreditAssessmentBodyIncomeSourceType1
from ..models.create_end_user_credit_assessment_body_income_source_type_2_type_1 import check_create_end_user_credit_assessment_body_income_source_type_2_type_1
from ..models.create_end_user_credit_assessment_body_income_source_type_2_type_1 import CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1
from ..models.create_end_user_credit_assessment_body_income_source_type_3_type_1 import check_create_end_user_credit_assessment_body_income_source_type_3_type_1
from ..models.create_end_user_credit_assessment_body_income_source_type_3_type_1 import CreateEndUserCreditAssessmentBodyIncomeSourceType3Type1
from ..models.create_end_user_credit_assessment_body_outcome import check_create_end_user_credit_assessment_body_outcome
from ..models.create_end_user_credit_assessment_body_outcome import CreateEndUserCreditAssessmentBodyOutcome
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateEndUserCreditAssessmentBody")



@_attrs_define
class CreateEndUserCreditAssessmentBody:
    """ 
        Attributes:
            assessed_on (datetime.date): The day of the assessment, today or earlier. Example: 2026-08-31.
            assessed_by (str):
            customer (CreateEndUserCreditAssessmentBodyCustomer):
            outcome (CreateEndUserCreditAssessmentBodyOutcome):
            told_text (str): What you told them about the cost and what happens if they can't pay.
            over_threshold (bool | None | Unset): For a new customer, whether the least they will pay for all of their
                services is over $1,000.
            payment_history_note (None | str | Unset):
            capacity_details (None | str | Unset): How they can afford it. We encrypt it.
            income_source (CreateEndUserCreditAssessmentBodyIncomeSourceType1 |
                CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1 |
                CreateEndUserCreditAssessmentBodyIncomeSourceType3Type1 | None | Unset):
            employment (CreateEndUserCreditAssessmentBodyEmploymentType1 |
                CreateEndUserCreditAssessmentBodyEmploymentType2Type1 | CreateEndUserCreditAssessmentBodyEmploymentType3Type1 |
                None | Unset):
            external_check_body (None | str | Unset): The credit reporting body.
            external_check_on (datetime.date | None | Unset):
            outcome_told_on (datetime.date | None | Unset):
            alternatives_text (None | str | Unset): The alternatives you told them about, such as a lower-cost contract or a
                pre-paid service.
            liability_told_on (datetime.date | None | Unset): When someone else is the main user of the service, the day you
                told the customer they stay liable.
     """

    assessed_on: datetime.date
    assessed_by: str
    customer: CreateEndUserCreditAssessmentBodyCustomer
    outcome: CreateEndUserCreditAssessmentBodyOutcome
    told_text: str
    over_threshold: bool | None | Unset = UNSET
    payment_history_note: None | str | Unset = UNSET
    capacity_details: None | str | Unset = UNSET
    income_source: CreateEndUserCreditAssessmentBodyIncomeSourceType1 | CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1 | CreateEndUserCreditAssessmentBodyIncomeSourceType3Type1 | None | Unset = UNSET
    employment: CreateEndUserCreditAssessmentBodyEmploymentType1 | CreateEndUserCreditAssessmentBodyEmploymentType2Type1 | CreateEndUserCreditAssessmentBodyEmploymentType3Type1 | None | Unset = UNSET
    external_check_body: None | str | Unset = UNSET
    external_check_on: datetime.date | None | Unset = UNSET
    outcome_told_on: datetime.date | None | Unset = UNSET
    alternatives_text: None | str | Unset = UNSET
    liability_told_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        assessed_on = self.assessed_on.isoformat()

        assessed_by = self.assessed_by

        customer: str = self.customer

        outcome: str = self.outcome

        told_text = self.told_text

        over_threshold: bool | None | Unset
        if isinstance(self.over_threshold, Unset):
            over_threshold = UNSET
        else:
            over_threshold = self.over_threshold

        payment_history_note: None | str | Unset
        if isinstance(self.payment_history_note, Unset):
            payment_history_note = UNSET
        else:
            payment_history_note = self.payment_history_note

        capacity_details: None | str | Unset
        if isinstance(self.capacity_details, Unset):
            capacity_details = UNSET
        else:
            capacity_details = self.capacity_details

        income_source: None | str | Unset
        if isinstance(self.income_source, Unset):
            income_source = UNSET
        elif isinstance(self.income_source, str):
            income_source = self.income_source
        elif isinstance(self.income_source, str):
            income_source = self.income_source
        elif isinstance(self.income_source, str):
            income_source = self.income_source
        else:
            income_source = self.income_source

        employment: None | str | Unset
        if isinstance(self.employment, Unset):
            employment = UNSET
        elif isinstance(self.employment, str):
            employment = self.employment
        elif isinstance(self.employment, str):
            employment = self.employment
        elif isinstance(self.employment, str):
            employment = self.employment
        else:
            employment = self.employment

        external_check_body: None | str | Unset
        if isinstance(self.external_check_body, Unset):
            external_check_body = UNSET
        else:
            external_check_body = self.external_check_body

        external_check_on: None | str | Unset
        if isinstance(self.external_check_on, Unset):
            external_check_on = UNSET
        elif isinstance(self.external_check_on, datetime.date):
            external_check_on = self.external_check_on.isoformat()
        else:
            external_check_on = self.external_check_on

        outcome_told_on: None | str | Unset
        if isinstance(self.outcome_told_on, Unset):
            outcome_told_on = UNSET
        elif isinstance(self.outcome_told_on, datetime.date):
            outcome_told_on = self.outcome_told_on.isoformat()
        else:
            outcome_told_on = self.outcome_told_on

        alternatives_text: None | str | Unset
        if isinstance(self.alternatives_text, Unset):
            alternatives_text = UNSET
        else:
            alternatives_text = self.alternatives_text

        liability_told_on: None | str | Unset
        if isinstance(self.liability_told_on, Unset):
            liability_told_on = UNSET
        elif isinstance(self.liability_told_on, datetime.date):
            liability_told_on = self.liability_told_on.isoformat()
        else:
            liability_told_on = self.liability_told_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "assessedOn": assessed_on,
            "assessedBy": assessed_by,
            "customer": customer,
            "outcome": outcome,
            "toldText": told_text,
        })
        if over_threshold is not UNSET:
            field_dict["overThreshold"] = over_threshold
        if payment_history_note is not UNSET:
            field_dict["paymentHistoryNote"] = payment_history_note
        if capacity_details is not UNSET:
            field_dict["capacityDetails"] = capacity_details
        if income_source is not UNSET:
            field_dict["incomeSource"] = income_source
        if employment is not UNSET:
            field_dict["employment"] = employment
        if external_check_body is not UNSET:
            field_dict["externalCheckBody"] = external_check_body
        if external_check_on is not UNSET:
            field_dict["externalCheckOn"] = external_check_on
        if outcome_told_on is not UNSET:
            field_dict["outcomeToldOn"] = outcome_told_on
        if alternatives_text is not UNSET:
            field_dict["alternativesText"] = alternatives_text
        if liability_told_on is not UNSET:
            field_dict["liabilityToldOn"] = liability_told_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assessed_on = datetime.date.fromisoformat(d.pop("assessedOn"))




        assessed_by = d.pop("assessedBy")

        customer = check_create_end_user_credit_assessment_body_customer(d.pop("customer"))




        outcome = check_create_end_user_credit_assessment_body_outcome(d.pop("outcome"))




        told_text = d.pop("toldText")

        def _parse_over_threshold(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        over_threshold = _parse_over_threshold(d.pop("overThreshold", UNSET))


        def _parse_payment_history_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_history_note = _parse_payment_history_note(d.pop("paymentHistoryNote", UNSET))


        def _parse_capacity_details(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        capacity_details = _parse_capacity_details(d.pop("capacityDetails", UNSET))


        def _parse_income_source(data: object) -> CreateEndUserCreditAssessmentBodyIncomeSourceType1 | CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1 | CreateEndUserCreditAssessmentBodyIncomeSourceType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_1 = check_create_end_user_credit_assessment_body_income_source_type_1(data)



                return income_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_2_type_1 = check_create_end_user_credit_assessment_body_income_source_type_2_type_1(data)



                return income_source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_3_type_1 = check_create_end_user_credit_assessment_body_income_source_type_3_type_1(data)



                return income_source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEndUserCreditAssessmentBodyIncomeSourceType1 | CreateEndUserCreditAssessmentBodyIncomeSourceType2Type1 | CreateEndUserCreditAssessmentBodyIncomeSourceType3Type1 | None | Unset, data)

        income_source = _parse_income_source(d.pop("incomeSource", UNSET))


        def _parse_employment(data: object) -> CreateEndUserCreditAssessmentBodyEmploymentType1 | CreateEndUserCreditAssessmentBodyEmploymentType2Type1 | CreateEndUserCreditAssessmentBodyEmploymentType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_1 = check_create_end_user_credit_assessment_body_employment_type_1(data)



                return employment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_2_type_1 = check_create_end_user_credit_assessment_body_employment_type_2_type_1(data)



                return employment_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_3_type_1 = check_create_end_user_credit_assessment_body_employment_type_3_type_1(data)



                return employment_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEndUserCreditAssessmentBodyEmploymentType1 | CreateEndUserCreditAssessmentBodyEmploymentType2Type1 | CreateEndUserCreditAssessmentBodyEmploymentType3Type1 | None | Unset, data)

        employment = _parse_employment(d.pop("employment", UNSET))


        def _parse_external_check_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_check_body = _parse_external_check_body(d.pop("externalCheckBody", UNSET))


        def _parse_external_check_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                external_check_on_type_0 = datetime.date.fromisoformat(data)



                return external_check_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        external_check_on = _parse_external_check_on(d.pop("externalCheckOn", UNSET))


        def _parse_outcome_told_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_told_on_type_0 = datetime.date.fromisoformat(data)



                return outcome_told_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        outcome_told_on = _parse_outcome_told_on(d.pop("outcomeToldOn", UNSET))


        def _parse_alternatives_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alternatives_text = _parse_alternatives_text(d.pop("alternativesText", UNSET))


        def _parse_liability_told_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                liability_told_on_type_0 = datetime.date.fromisoformat(data)



                return liability_told_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        liability_told_on = _parse_liability_told_on(d.pop("liabilityToldOn", UNSET))


        create_end_user_credit_assessment_body = cls(
            assessed_on=assessed_on,
            assessed_by=assessed_by,
            customer=customer,
            outcome=outcome,
            told_text=told_text,
            over_threshold=over_threshold,
            payment_history_note=payment_history_note,
            capacity_details=capacity_details,
            income_source=income_source,
            employment=employment,
            external_check_body=external_check_body,
            external_check_on=external_check_on,
            outcome_told_on=outcome_told_on,
            alternatives_text=alternatives_text,
            liability_told_on=liability_told_on,
        )


        create_end_user_credit_assessment_body.additional_properties = d
        return create_end_user_credit_assessment_body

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
