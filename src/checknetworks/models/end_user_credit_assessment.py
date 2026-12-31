from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_credit_assessment_customer import check_end_user_credit_assessment_customer
from ..models.end_user_credit_assessment_customer import EndUserCreditAssessmentCustomer
from ..models.end_user_credit_assessment_employment_type_1 import check_end_user_credit_assessment_employment_type_1
from ..models.end_user_credit_assessment_employment_type_1 import EndUserCreditAssessmentEmploymentType1
from ..models.end_user_credit_assessment_employment_type_2_type_1 import check_end_user_credit_assessment_employment_type_2_type_1
from ..models.end_user_credit_assessment_employment_type_2_type_1 import EndUserCreditAssessmentEmploymentType2Type1
from ..models.end_user_credit_assessment_employment_type_3_type_1 import check_end_user_credit_assessment_employment_type_3_type_1
from ..models.end_user_credit_assessment_employment_type_3_type_1 import EndUserCreditAssessmentEmploymentType3Type1
from ..models.end_user_credit_assessment_income_source_type_1 import check_end_user_credit_assessment_income_source_type_1
from ..models.end_user_credit_assessment_income_source_type_1 import EndUserCreditAssessmentIncomeSourceType1
from ..models.end_user_credit_assessment_income_source_type_2_type_1 import check_end_user_credit_assessment_income_source_type_2_type_1
from ..models.end_user_credit_assessment_income_source_type_2_type_1 import EndUserCreditAssessmentIncomeSourceType2Type1
from ..models.end_user_credit_assessment_income_source_type_3_type_1 import check_end_user_credit_assessment_income_source_type_3_type_1
from ..models.end_user_credit_assessment_income_source_type_3_type_1 import EndUserCreditAssessmentIncomeSourceType3Type1
from ..models.end_user_credit_assessment_outcome import check_end_user_credit_assessment_outcome
from ..models.end_user_credit_assessment_outcome import EndUserCreditAssessmentOutcome
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.end_user_credit_assessment_payment_history_type_0 import EndUserCreditAssessmentPaymentHistoryType0
  from ..models.end_user_record_file import EndUserRecordFile





T = TypeVar("T", bound="EndUserCreditAssessment")



@_attrs_define
class EndUserCreditAssessment:
    """ Your credit assessment of an end user.

        Attributes:
            id (UUID):  Example: 0c7a5e31-94db-4f28-8a16-2b9d6e4f7c53.
            assessed_on (datetime.date):  Example: 2026-08-31.
            assessed_by (str):
            customer (EndUserCreditAssessmentCustomer):
            over_threshold (bool): A new customer whose services come to over $1,000 at the least.
            payment_history (EndUserCreditAssessmentPaymentHistoryType0 | None): What the invoices we sent them for you
                showed that day. Null for a new customer, or with no invoices.
            payment_history_note (None | str):
            capacity_details (None | str): How they can afford it.
            income_source (EndUserCreditAssessmentIncomeSourceType1 | EndUserCreditAssessmentIncomeSourceType2Type1 |
                EndUserCreditAssessmentIncomeSourceType3Type1 | None):
            employment (EndUserCreditAssessmentEmploymentType1 | EndUserCreditAssessmentEmploymentType2Type1 |
                EndUserCreditAssessmentEmploymentType3Type1 | None):
            external_check_body (None | str): The credit reporting body that made the external check.
            external_check_on (datetime.date | None):
            outcome (EndUserCreditAssessmentOutcome): `hardship` is able to pay only with substantial hardship.
            told_text (str): What you told them about the cost and what happens if they can't pay.
            outcome_told_on (datetime.date | None):
            alternatives_text (None | str):
            liability_told_on (datetime.date | None): The day you told them they stay liable, when someone else is the main
                user of the service.
            files (list[EndUserRecordFile]):
            created_at (datetime.datetime | None):
     """

    id: UUID
    assessed_on: datetime.date
    assessed_by: str
    customer: EndUserCreditAssessmentCustomer
    over_threshold: bool
    payment_history: EndUserCreditAssessmentPaymentHistoryType0 | None
    payment_history_note: None | str
    capacity_details: None | str
    income_source: EndUserCreditAssessmentIncomeSourceType1 | EndUserCreditAssessmentIncomeSourceType2Type1 | EndUserCreditAssessmentIncomeSourceType3Type1 | None
    employment: EndUserCreditAssessmentEmploymentType1 | EndUserCreditAssessmentEmploymentType2Type1 | EndUserCreditAssessmentEmploymentType3Type1 | None
    external_check_body: None | str
    external_check_on: datetime.date | None
    outcome: EndUserCreditAssessmentOutcome
    told_text: str
    outcome_told_on: datetime.date | None
    alternatives_text: None | str
    liability_told_on: datetime.date | None
    files: list[EndUserRecordFile]
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.end_user_credit_assessment_payment_history_type_0 import EndUserCreditAssessmentPaymentHistoryType0 # noqa: PLC0415
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        id = str(self.id)

        assessed_on = self.assessed_on.isoformat()

        assessed_by = self.assessed_by

        customer: str = self.customer

        over_threshold = self.over_threshold

        payment_history: dict[str, Any] | None
        if isinstance(self.payment_history, EndUserCreditAssessmentPaymentHistoryType0):
            payment_history = self.payment_history.to_dict()
        else:
            payment_history = self.payment_history

        payment_history_note: None | str
        payment_history_note = self.payment_history_note

        capacity_details: None | str
        capacity_details = self.capacity_details

        income_source: None | str
        if isinstance(self.income_source, str):
            income_source = self.income_source
        elif isinstance(self.income_source, str):
            income_source = self.income_source
        elif isinstance(self.income_source, str):
            income_source = self.income_source
        else:
            income_source = self.income_source

        employment: None | str
        if isinstance(self.employment, str):
            employment = self.employment
        elif isinstance(self.employment, str):
            employment = self.employment
        elif isinstance(self.employment, str):
            employment = self.employment
        else:
            employment = self.employment

        external_check_body: None | str
        external_check_body = self.external_check_body

        external_check_on: None | str
        if isinstance(self.external_check_on, datetime.date):
            external_check_on = self.external_check_on.isoformat()
        else:
            external_check_on = self.external_check_on

        outcome: str = self.outcome

        told_text = self.told_text

        outcome_told_on: None | str
        if isinstance(self.outcome_told_on, datetime.date):
            outcome_told_on = self.outcome_told_on.isoformat()
        else:
            outcome_told_on = self.outcome_told_on

        alternatives_text: None | str
        alternatives_text = self.alternatives_text

        liability_told_on: None | str
        if isinstance(self.liability_told_on, datetime.date):
            liability_told_on = self.liability_told_on.isoformat()
        else:
            liability_told_on = self.liability_told_on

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
            "assessedOn": assessed_on,
            "assessedBy": assessed_by,
            "customer": customer,
            "overThreshold": over_threshold,
            "paymentHistory": payment_history,
            "paymentHistoryNote": payment_history_note,
            "capacityDetails": capacity_details,
            "incomeSource": income_source,
            "employment": employment,
            "externalCheckBody": external_check_body,
            "externalCheckOn": external_check_on,
            "outcome": outcome,
            "toldText": told_text,
            "outcomeToldOn": outcome_told_on,
            "alternativesText": alternatives_text,
            "liabilityToldOn": liability_told_on,
            "files": files,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.end_user_credit_assessment_payment_history_type_0 import EndUserCreditAssessmentPaymentHistoryType0 # noqa: PLC0415
        from ..models.end_user_record_file import EndUserRecordFile # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        assessed_on = datetime.date.fromisoformat(d.pop("assessedOn"))




        assessed_by = d.pop("assessedBy")

        customer = check_end_user_credit_assessment_customer(d.pop("customer"))




        over_threshold = d.pop("overThreshold")

        def _parse_payment_history(data: object) -> EndUserCreditAssessmentPaymentHistoryType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_history_type_0 = EndUserCreditAssessmentPaymentHistoryType0.from_dict(data)



                return payment_history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserCreditAssessmentPaymentHistoryType0 | None, data)

        payment_history = _parse_payment_history(d.pop("paymentHistory"))


        def _parse_payment_history_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payment_history_note = _parse_payment_history_note(d.pop("paymentHistoryNote"))


        def _parse_capacity_details(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        capacity_details = _parse_capacity_details(d.pop("capacityDetails"))


        def _parse_income_source(data: object) -> EndUserCreditAssessmentIncomeSourceType1 | EndUserCreditAssessmentIncomeSourceType2Type1 | EndUserCreditAssessmentIncomeSourceType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_1 = check_end_user_credit_assessment_income_source_type_1(data)



                return income_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_2_type_1 = check_end_user_credit_assessment_income_source_type_2_type_1(data)



                return income_source_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                income_source_type_3_type_1 = check_end_user_credit_assessment_income_source_type_3_type_1(data)



                return income_source_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserCreditAssessmentIncomeSourceType1 | EndUserCreditAssessmentIncomeSourceType2Type1 | EndUserCreditAssessmentIncomeSourceType3Type1 | None, data)

        income_source = _parse_income_source(d.pop("incomeSource"))


        def _parse_employment(data: object) -> EndUserCreditAssessmentEmploymentType1 | EndUserCreditAssessmentEmploymentType2Type1 | EndUserCreditAssessmentEmploymentType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_1 = check_end_user_credit_assessment_employment_type_1(data)



                return employment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_2_type_1 = check_end_user_credit_assessment_employment_type_2_type_1(data)



                return employment_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                employment_type_3_type_1 = check_end_user_credit_assessment_employment_type_3_type_1(data)



                return employment_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EndUserCreditAssessmentEmploymentType1 | EndUserCreditAssessmentEmploymentType2Type1 | EndUserCreditAssessmentEmploymentType3Type1 | None, data)

        employment = _parse_employment(d.pop("employment"))


        def _parse_external_check_body(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_check_body = _parse_external_check_body(d.pop("externalCheckBody"))


        def _parse_external_check_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                external_check_on_type_0 = datetime.date.fromisoformat(data)



                return external_check_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        external_check_on = _parse_external_check_on(d.pop("externalCheckOn"))


        outcome = check_end_user_credit_assessment_outcome(d.pop("outcome"))




        told_text = d.pop("toldText")

        def _parse_outcome_told_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_told_on_type_0 = datetime.date.fromisoformat(data)



                return outcome_told_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        outcome_told_on = _parse_outcome_told_on(d.pop("outcomeToldOn"))


        def _parse_alternatives_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        alternatives_text = _parse_alternatives_text(d.pop("alternativesText"))


        def _parse_liability_told_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                liability_told_on_type_0 = datetime.date.fromisoformat(data)



                return liability_told_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        liability_told_on = _parse_liability_told_on(d.pop("liabilityToldOn"))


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


        end_user_credit_assessment = cls(
            id=id,
            assessed_on=assessed_on,
            assessed_by=assessed_by,
            customer=customer,
            over_threshold=over_threshold,
            payment_history=payment_history,
            payment_history_note=payment_history_note,
            capacity_details=capacity_details,
            income_source=income_source,
            employment=employment,
            external_check_body=external_check_body,
            external_check_on=external_check_on,
            outcome=outcome,
            told_text=told_text,
            outcome_told_on=outcome_told_on,
            alternatives_text=alternatives_text,
            liability_told_on=liability_told_on,
            files=files,
            created_at=created_at,
        )


        end_user_credit_assessment.additional_properties = d
        return end_user_credit_assessment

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
