from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_channel import check_complaint_channel
from ..models.complaint_channel import ComplaintChannel
from ..models.complaint_urgent_reason_type_1 import check_complaint_urgent_reason_type_1
from ..models.complaint_urgent_reason_type_1 import ComplaintUrgentReasonType1
from ..models.complaint_urgent_reason_type_2_type_1 import check_complaint_urgent_reason_type_2_type_1
from ..models.complaint_urgent_reason_type_2_type_1 import ComplaintUrgentReasonType2Type1
from ..models.complaint_urgent_reason_type_3_type_1 import check_complaint_urgent_reason_type_3_type_1
from ..models.complaint_urgent_reason_type_3_type_1 import ComplaintUrgentReasonType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ComplaintIntake")



@_attrs_define
class ComplaintIntake:
    """ What you record when you take a complaint.

        Attributes:
            channel (ComplaintChannel | Unset): How the complaint came in. One made by phone, by live chat or in person must
                be acknowledged straight away, and any other within 2 working days. Example: phone.
            received_at (datetime.datetime | None | Unset): When you received it. Every deadline counts from this time. A
                time in the future is a 422. Example: 2027-01-12T04:30:00Z.
            urgent (bool | Unset): An urgent complaint, with the shorter resolution deadline. Default: False.
            urgent_reason (ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 |
                None | Unset): Why the complaint is urgent. `hardship_disconnection`: the consumer is in financial hardship and
                may be disconnected. `disconnection_no_due_process`: they were disconnected, or will be, without due process.
                `priority_assistance`: they receive Priority Assistance for the service. `safety_threat`: there is a threat to
                someone's safety, such as family violence. Only the login that raised a safety complaint sees it in your end
                user's portal, and your partners never see it. Example: hardship_disconnection.
            billing_error (bool | Unset): The complaint is about a billing error, which adds a second deadline,
                `billingErrorDueAt`. Default: False.
            billing_period_end (datetime.date | None | Unset): The last day of the end user's next bill period, when you
                bill them outside our platform. Without it the billing error is due in 30 calendar days. Ignored where we bill
                them. Example: 2027-02-28.
            disputed_invoice (None | str | Unset): The number of the end user's invoice they dispute. It must be one issued
                to them. Send it with `disputedAmount`. Example: INV-000123.
            disputed_amount (None | str | Unset): How much of that invoice they dispute, no more than it charged. Example:
                49.95.
            acknowledged (bool | Unset): You acknowledged it on the call or in person, as it was made. Refused for any other
                `channel`. We still email your end user their reference, where we can. Default: False.
            service_not_working (bool | Unset): They said their service isn't working. Decide straight away whether it is a
                network outage complaint, with `POST /tickets/{ticketRef}/outage-complaint`. Default: False.
     """

    channel: ComplaintChannel | Unset = UNSET
    received_at: datetime.datetime | None | Unset = UNSET
    urgent: bool | Unset = False
    urgent_reason: ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None | Unset = UNSET
    billing_error: bool | Unset = False
    billing_period_end: datetime.date | None | Unset = UNSET
    disputed_invoice: None | str | Unset = UNSET
    disputed_amount: None | str | Unset = UNSET
    acknowledged: bool | Unset = False
    service_not_working: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel


        received_at: None | str | Unset
        if isinstance(self.received_at, Unset):
            received_at = UNSET
        elif isinstance(self.received_at, datetime.datetime):
            received_at = self.received_at.isoformat()
        else:
            received_at = self.received_at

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

        acknowledged = self.acknowledged

        service_not_working = self.service_not_working


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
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
        if acknowledged is not UNSET:
            field_dict["acknowledged"] = acknowledged
        if service_not_working is not UNSET:
            field_dict["serviceNotWorking"] = service_not_working

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: ComplaintChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = check_complaint_channel(_channel)




        def _parse_received_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                received_at_type_0 = datetime.datetime.fromisoformat(data)



                return received_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        received_at = _parse_received_at(d.pop("receivedAt", UNSET))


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


        acknowledged = d.pop("acknowledged", UNSET)

        service_not_working = d.pop("serviceNotWorking", UNSET)

        complaint_intake = cls(
            channel=channel,
            received_at=received_at,
            urgent=urgent,
            urgent_reason=urgent_reason,
            billing_error=billing_error,
            billing_period_end=billing_period_end,
            disputed_invoice=disputed_invoice,
            disputed_amount=disputed_amount,
            acknowledged=acknowledged,
            service_not_working=service_not_working,
        )


        complaint_intake.additional_properties = d
        return complaint_intake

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
