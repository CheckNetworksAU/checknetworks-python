from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_dispute_event_data_outcome import check_webhook_dispute_event_data_outcome
from ..models.webhook_dispute_event_data_outcome import WebhookDisputeEventDataOutcome
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookDisputeEventData")



@_attrs_define
class WebhookDisputeEventData:
    """ 
        Attributes:
            dispute_id (UUID): The dispute's `id`, matching `GET /account/invoice-disputes`.
            invoice_id (str): The disputed invoice's `id`, a ULID. It matches the /account/invoices endpoints. Example:
                01jd3z6r9k2m4n8p0q5s7t1v3w.
            invoice_number (None | str):  Example: INV-000123.
            invoice_line_id (None | UUID): The line disputed, when the dispute names one, by its public id as the invoice's
                `lineItems[].id`.
            amount_disputed (str): The amount disputed, GST-inclusive as it appears on the invoice, as a dollar string. It
                has no GST split of its own until it is credited. Example: 55.00.
            currency (str):  Example: AUD.
            reason (None | str | Unset): The reason given. On `dispute.raised` only.
            raised_at (datetime.datetime | None | Unset): `dispute.raised` only.
            outcome (WebhookDisputeEventDataOutcome | Unset): On `dispute.decided` only. `resolved_credited` means we issued
                a credit note and sent `creditNote.issued`. `resolved_no_change` means it closed with nothing owed either way,
                such as a withdrawn or duplicate dispute. `rejected` means the charge stands and is collected as normal.
            amount_credited_ex_gst (None | str | Unset): The credit without GST. Null when nothing was credited. On
                `dispute.decided` only. Example: 50.00.
            amount_credited_gst (None | str | Unset): The GST credited. On `dispute.decided` only. Example: 5.00.
            amount_credited_inc_gst (None | str | Unset): The credit with GST. On `dispute.decided` only. Example: 55.00.
            credit_note_id (None | str | Unset): The `id` of the credit note issued, a ULID, when credited. On
                `dispute.decided` only.
            credit_note_number (None | str | Unset): `dispute.decided` only.
            decided_at (datetime.datetime | None | Unset): `dispute.decided` only.
     """

    dispute_id: UUID
    invoice_id: str
    invoice_number: None | str
    invoice_line_id: None | UUID
    amount_disputed: str
    currency: str
    reason: None | str | Unset = UNSET
    raised_at: datetime.datetime | None | Unset = UNSET
    outcome: WebhookDisputeEventDataOutcome | Unset = UNSET
    amount_credited_ex_gst: None | str | Unset = UNSET
    amount_credited_gst: None | str | Unset = UNSET
    amount_credited_inc_gst: None | str | Unset = UNSET
    credit_note_id: None | str | Unset = UNSET
    credit_note_number: None | str | Unset = UNSET
    decided_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        dispute_id = str(self.dispute_id)

        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        invoice_line_id: None | str
        if isinstance(self.invoice_line_id, UUID):
            invoice_line_id = str(self.invoice_line_id)
        else:
            invoice_line_id = self.invoice_line_id

        amount_disputed = self.amount_disputed

        currency = self.currency

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        raised_at: None | str | Unset
        if isinstance(self.raised_at, Unset):
            raised_at = UNSET
        elif isinstance(self.raised_at, datetime.datetime):
            raised_at = self.raised_at.isoformat()
        else:
            raised_at = self.raised_at

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome


        amount_credited_ex_gst: None | str | Unset
        if isinstance(self.amount_credited_ex_gst, Unset):
            amount_credited_ex_gst = UNSET
        else:
            amount_credited_ex_gst = self.amount_credited_ex_gst

        amount_credited_gst: None | str | Unset
        if isinstance(self.amount_credited_gst, Unset):
            amount_credited_gst = UNSET
        else:
            amount_credited_gst = self.amount_credited_gst

        amount_credited_inc_gst: None | str | Unset
        if isinstance(self.amount_credited_inc_gst, Unset):
            amount_credited_inc_gst = UNSET
        else:
            amount_credited_inc_gst = self.amount_credited_inc_gst

        credit_note_id: None | str | Unset
        if isinstance(self.credit_note_id, Unset):
            credit_note_id = UNSET
        else:
            credit_note_id = self.credit_note_id

        credit_note_number: None | str | Unset
        if isinstance(self.credit_note_number, Unset):
            credit_note_number = UNSET
        else:
            credit_note_number = self.credit_note_number

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "disputeId": dispute_id,
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "invoiceLineId": invoice_line_id,
            "amountDisputed": amount_disputed,
            "currency": currency,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason
        if raised_at is not UNSET:
            field_dict["raisedAt"] = raised_at
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if amount_credited_ex_gst is not UNSET:
            field_dict["amountCreditedExGst"] = amount_credited_ex_gst
        if amount_credited_gst is not UNSET:
            field_dict["amountCreditedGst"] = amount_credited_gst
        if amount_credited_inc_gst is not UNSET:
            field_dict["amountCreditedIncGst"] = amount_credited_inc_gst
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if credit_note_number is not UNSET:
            field_dict["creditNoteNumber"] = credit_note_number
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dispute_id = UUID(d.pop("disputeId"))




        invoice_id = d.pop("invoiceId")

        def _parse_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber"))


        def _parse_invoice_line_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invoice_line_id_type_0 = UUID(data)



                return invoice_line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        invoice_line_id = _parse_invoice_line_id(d.pop("invoiceLineId"))


        amount_disputed = d.pop("amountDisputed")

        currency = d.pop("currency")

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        def _parse_raised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                raised_at_type_0 = datetime.datetime.fromisoformat(data)



                return raised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        raised_at = _parse_raised_at(d.pop("raisedAt", UNSET))


        _outcome = d.pop("outcome", UNSET)
        outcome: WebhookDisputeEventDataOutcome | Unset
        if isinstance(_outcome,  Unset):
            outcome = UNSET
        else:
            outcome = check_webhook_dispute_event_data_outcome(_outcome)




        def _parse_amount_credited_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_credited_ex_gst = _parse_amount_credited_ex_gst(d.pop("amountCreditedExGst", UNSET))


        def _parse_amount_credited_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_credited_gst = _parse_amount_credited_gst(d.pop("amountCreditedGst", UNSET))


        def _parse_amount_credited_inc_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        amount_credited_inc_gst = _parse_amount_credited_inc_gst(d.pop("amountCreditedIncGst", UNSET))


        def _parse_credit_note_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_id = _parse_credit_note_id(d.pop("creditNoteId", UNSET))


        def _parse_credit_note_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_number = _parse_credit_note_number(d.pop("creditNoteNumber", UNSET))


        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))


        webhook_dispute_event_data = cls(
            dispute_id=dispute_id,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            invoice_line_id=invoice_line_id,
            amount_disputed=amount_disputed,
            currency=currency,
            reason=reason,
            raised_at=raised_at,
            outcome=outcome,
            amount_credited_ex_gst=amount_credited_ex_gst,
            amount_credited_gst=amount_credited_gst,
            amount_credited_inc_gst=amount_credited_inc_gst,
            credit_note_id=credit_note_id,
            credit_note_number=credit_note_number,
            decided_at=decided_at,
        )


        webhook_dispute_event_data.additional_properties = d
        return webhook_dispute_event_data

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
