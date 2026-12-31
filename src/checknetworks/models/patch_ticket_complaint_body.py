from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_cause_type_1 import check_complaint_cause_type_1
from ..models.complaint_cause_type_1 import ComplaintCauseType1
from ..models.complaint_cause_type_2_type_1 import check_complaint_cause_type_2_type_1
from ..models.complaint_cause_type_2_type_1 import ComplaintCauseType2Type1
from ..models.complaint_cause_type_3_type_1 import check_complaint_cause_type_3_type_1
from ..models.complaint_cause_type_3_type_1 import ComplaintCauseType3Type1
from ..models.complaint_urgent_reason_type_1 import check_complaint_urgent_reason_type_1
from ..models.complaint_urgent_reason_type_1 import ComplaintUrgentReasonType1
from ..models.complaint_urgent_reason_type_2_type_1 import check_complaint_urgent_reason_type_2_type_1
from ..models.complaint_urgent_reason_type_2_type_1 import ComplaintUrgentReasonType2Type1
from ..models.complaint_urgent_reason_type_3_type_1 import check_complaint_urgent_reason_type_3_type_1
from ..models.complaint_urgent_reason_type_3_type_1 import ComplaintUrgentReasonType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PatchTicketComplaintBody")



@_attrs_define
class PatchTicketComplaintBody:
    """ 
        Attributes:
            urgent (bool | Unset): Needed unless you send `billingError`, the invoice they dispute or a field of the record.
            urgent_reason (ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 |
                None | Unset): Why the complaint is urgent. `hardship_disconnection`: the consumer is in financial hardship and
                may be disconnected. `disconnection_no_due_process`: they were disconnected, or will be, without due process.
                `priority_assistance`: they receive Priority Assistance for the service. `safety_threat`: there is a threat to
                someone's safety, such as family violence. Only the login that raised a safety complaint sees it in your end
                user's portal, and your partners never see it. Example: hardship_disconnection.
            billing_error (bool | Unset): Needed with `billingPeriodEnd`. Sent as `true` without it, the period end is
                cleared.
            billing_period_end (datetime.date | None | Unset): The last day of the end user's next bill period. Ignored
                where we bill them. Example: 2027-02-28.
            disputed_invoice (None | str | Unset): The number of the end user's invoice they dispute. Send it with
                `disputedAmount`. Send both as null to clear them. Example: INV-000123.
            disputed_amount (None | str | Unset): How much of that invoice they dispute, no more than it charged. Example:
                49.95.
            representative_name (None | str | Unset): The person speaking for your end user.
            representative_contact (None | str | Unset): That person's phone number or email address.
            investigation (None | str | Unset): What you found.
            agreed_actions (None | str | Unset): What you agreed with your end user.
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset): What caused
                the complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
     """

    urgent: bool | Unset = UNSET
    urgent_reason: ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None | Unset = UNSET
    billing_error: bool | Unset = UNSET
    billing_period_end: datetime.date | None | Unset = UNSET
    disputed_invoice: None | str | Unset = UNSET
    disputed_amount: None | str | Unset = UNSET
    representative_name: None | str | Unset = UNSET
    representative_contact: None | str | Unset = UNSET
    investigation: None | str | Unset = UNSET
    agreed_actions: None | str | Unset = UNSET
    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        urgent = self.urgent

        urgent_reason: None | str | Unset
        if isinstance(self.urgent_reason, Unset):
            urgent_reason = UNSET
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        else:
            urgent_reason = self.urgent_reason

        billing_error = self.billing_error

        billing_period_end: None | str | Unset
        if isinstance(self.billing_period_end, Unset):
            billing_period_end = UNSET
        elif isinstance(self.billing_period_end, datetime.date):
            billing_period_end = self.billing_period_end.isoformat()
        else:
            billing_period_end = self.billing_period_end

        disputed_invoice: None | str | Unset
        if isinstance(self.disputed_invoice, Unset):
            disputed_invoice = UNSET
        else:
            disputed_invoice = self.disputed_invoice

        disputed_amount: None | str | Unset
        if isinstance(self.disputed_amount, Unset):
            disputed_amount = UNSET
        else:
            disputed_amount = self.disputed_amount

        representative_name: None | str | Unset
        if isinstance(self.representative_name, Unset):
            representative_name = UNSET
        else:
            representative_name = self.representative_name

        representative_contact: None | str | Unset
        if isinstance(self.representative_contact, Unset):
            representative_contact = UNSET
        else:
            representative_contact = self.representative_contact

        investigation: None | str | Unset
        if isinstance(self.investigation, Unset):
            investigation = UNSET
        else:
            investigation = self.investigation

        agreed_actions: None | str | Unset
        if isinstance(self.agreed_actions, Unset):
            agreed_actions = UNSET
        else:
            agreed_actions = self.agreed_actions

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        else:
            cause = self.cause


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if urgent is not UNSET:
            field_dict["urgent"] = urgent
        if urgent_reason is not UNSET:
            field_dict["urgentReason"] = urgent_reason
        if billing_error is not UNSET:
            field_dict["billingError"] = billing_error
        if billing_period_end is not UNSET:
            field_dict["billingPeriodEnd"] = billing_period_end
        if disputed_invoice is not UNSET:
            field_dict["disputedInvoice"] = disputed_invoice
        if disputed_amount is not UNSET:
            field_dict["disputedAmount"] = disputed_amount
        if representative_name is not UNSET:
            field_dict["representativeName"] = representative_name
        if representative_contact is not UNSET:
            field_dict["representativeContact"] = representative_contact
        if investigation is not UNSET:
            field_dict["investigation"] = investigation
        if agreed_actions is not UNSET:
            field_dict["agreedActions"] = agreed_actions
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        urgent = d.pop("urgent", UNSET)

        def _parse_urgent_reason(data: object) -> ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_1 = check_complaint_urgent_reason_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_2_type_1 = check_complaint_urgent_reason_type_2_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_3_type_1 = check_complaint_urgent_reason_type_3_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None | Unset, data)

        urgent_reason = _parse_urgent_reason(d.pop("urgentReason", UNSET))


        billing_error = d.pop("billingError", UNSET)

        def _parse_billing_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_period_end_type_0 = datetime.date.fromisoformat(data)



                return billing_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        billing_period_end = _parse_billing_period_end(d.pop("billingPeriodEnd", UNSET))


        def _parse_disputed_invoice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        disputed_invoice = _parse_disputed_invoice(d.pop("disputedInvoice", UNSET))


        def _parse_disputed_amount(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        disputed_amount = _parse_disputed_amount(d.pop("disputedAmount", UNSET))


        def _parse_representative_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_name = _parse_representative_name(d.pop("representativeName", UNSET))


        def _parse_representative_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_contact = _parse_representative_contact(d.pop("representativeContact", UNSET))


        def _parse_investigation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        investigation = _parse_investigation(d.pop("investigation", UNSET))


        def _parse_agreed_actions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_actions = _parse_agreed_actions(d.pop("agreedActions", UNSET))


        def _parse_cause(data: object) -> ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_1 = check_complaint_cause_type_1(data)



                return componentsschemas_complaint_cause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_2_type_1 = check_complaint_cause_type_2_type_1(data)



                return componentsschemas_complaint_cause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_3_type_1 = check_complaint_cause_type_3_type_1(data)



                return componentsschemas_complaint_cause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))


        patch_ticket_complaint_body = cls(
            urgent=urgent,
            urgent_reason=urgent_reason,
            billing_error=billing_error,
            billing_period_end=billing_period_end,
            disputed_invoice=disputed_invoice,
            disputed_amount=disputed_amount,
            representative_name=representative_name,
            representative_contact=representative_contact,
            investigation=investigation,
            agreed_actions=agreed_actions,
            cause=cause,
        )


        patch_ticket_complaint_body.additional_properties = d
        return patch_ticket_complaint_body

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
