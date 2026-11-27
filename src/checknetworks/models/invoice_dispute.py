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






T = TypeVar("T", bound="InvoiceDispute")



@_attrs_define
class InvoiceDispute:
    """ A dispute you raised on one of our invoices, and where it is up to.

        Attributes:
            id (UUID | Unset): The dispute's public id.
            invoice_id (str | Unset): The invoice's `id`, which is a ULID, as `GET /account/invoices` gives it.
            invoice_number (None | str | Unset):
            line_id (None | Unset | UUID): The line disputed, by its public id, which is the invoice's `lineItems[].id`.
                Null for the invoice as a whole.
            line_description (None | str | Unset):
            status (str | Unset): Where the dispute is up to, as the portal shows it.
            amount (str | Unset): The amount disputed, with GST. Example: 45.00.
            currency (str | Unset):  Example: AUD.
            reason (str | Unset):
            ticket_ref (None | str | Unset): The support ticket the dispute opened.
            credit_note_id (None | str | Unset): The credit note it was resolved with, if any.
            credit_note_number (None | str | Unset):
            resolution_notes (None | str | Unset):
            raised_at (datetime.datetime | None | Unset):
            resolved_at (datetime.datetime | None | Unset):
     """

    id: UUID | Unset = UNSET
    invoice_id: str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    line_id: None | Unset | UUID = UNSET
    line_description: None | str | Unset = UNSET
    status: str | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    reason: str | Unset = UNSET
    ticket_ref: None | str | Unset = UNSET
    credit_note_id: None | str | Unset = UNSET
    credit_note_number: None | str | Unset = UNSET
    resolution_notes: None | str | Unset = UNSET
    raised_at: datetime.datetime | None | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        invoice_id = self.invoice_id

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        line_id: None | str | Unset
        if isinstance(self.line_id, Unset):
            line_id = UNSET
        elif isinstance(self.line_id, UUID):
            line_id = str(self.line_id)
        else:
            line_id = self.line_id

        line_description: None | str | Unset
        if isinstance(self.line_description, Unset):
            line_description = UNSET
        else:
            line_description = self.line_description

        status = self.status

        amount = self.amount

        currency = self.currency

        reason = self.reason

        ticket_ref: None | str | Unset
        if isinstance(self.ticket_ref, Unset):
            ticket_ref = UNSET
        else:
            ticket_ref = self.ticket_ref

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

        resolution_notes: None | str | Unset
        if isinstance(self.resolution_notes, Unset):
            resolution_notes = UNSET
        else:
            resolution_notes = self.resolution_notes

        raised_at: None | str | Unset
        if isinstance(self.raised_at, Unset):
            raised_at = UNSET
        elif isinstance(self.raised_at, datetime.datetime):
            raised_at = self.raised_at.isoformat()
        else:
            raised_at = self.raised_at

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if line_description is not UNSET:
            field_dict["lineDescription"] = line_description
        if status is not UNSET:
            field_dict["status"] = status
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if reason is not UNSET:
            field_dict["reason"] = reason
        if ticket_ref is not UNSET:
            field_dict["ticketRef"] = ticket_ref
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if credit_note_number is not UNSET:
            field_dict["creditNoteNumber"] = credit_note_number
        if resolution_notes is not UNSET:
            field_dict["resolutionNotes"] = resolution_notes
        if raised_at is not UNSET:
            field_dict["raisedAt"] = raised_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        invoice_id = d.pop("invoiceId", UNSET)

        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        def _parse_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                line_id_type_0 = UUID(data)



                return line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        line_id = _parse_line_id(d.pop("lineId", UNSET))


        def _parse_line_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_description = _parse_line_description(d.pop("lineDescription", UNSET))


        status = d.pop("status", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        reason = d.pop("reason", UNSET)

        def _parse_ticket_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket_ref = _parse_ticket_ref(d.pop("ticketRef", UNSET))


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


        def _parse_resolution_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution_notes = _parse_resolution_notes(d.pop("resolutionNotes", UNSET))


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


        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


        invoice_dispute = cls(
            id=id,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            line_id=line_id,
            line_description=line_description,
            status=status,
            amount=amount,
            currency=currency,
            reason=reason,
            ticket_ref=ticket_ref,
            credit_note_id=credit_note_id,
            credit_note_number=credit_note_number,
            resolution_notes=resolution_notes,
            raised_at=raised_at,
            resolved_at=resolved_at,
        )


        invoice_dispute.additional_properties = d
        return invoice_dispute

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
