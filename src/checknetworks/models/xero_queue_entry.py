from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.xero_queue_entry_direction import check_xero_queue_entry_direction
from ..models.xero_queue_entry_direction import XeroQueueEntryDirection
from ..models.xero_queue_entry_state import check_xero_queue_entry_state
from ..models.xero_queue_entry_state import XeroQueueEntryState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="XeroQueueEntry")



@_attrs_define
class XeroQueueEntry:
    """ One end-user ledger entry that has not reached Xero: the end user, the document it is for, and why.

        Attributes:
            entry_id (None | UUID): The ledger entry's public id, as the end-user ledger names it. Example:
                5c2e8a14-9b7d-4f31-8a6e-0d4c2f9b1e57.
            kind (str): What the entry is. It is `invoice_charge` for an invoice, `credit_note`, `payment`,
                `payment_reversal` for a dishonour or chargeback, or `adjustment`. Example: invoice_charge.
            amount_ex_gst (str): The entry's amount without GST, in dollars. It is unsigned. `direction` carries the sign.
                Example: 50.00.
            amount_gst (str):  Example: 5.00.
            amount_inc_gst (str):  Example: 55.00.
            currency (str):  Example: AUD.
            state (XeroQueueEntryState):
            end_user (None | str | Unset): The end user's number. Example: SA123456.
            end_user_name (None | str | Unset):  Example: Acme Retail.
            direction (XeroQueueEntryDirection | Unset): A debit adds to what the end user owes you. A credit takes from it.
            description (None | str | Unset):  Example: Invoice R1042-7.
            invoice_number (None | str | Unset): The end-user invoice the entry is for, when it is one. Example: R1042-7.
            credit_note_number (None | str | Unset): The end-user credit note the entry is for, when it is one.
            occurred_at (datetime.datetime | None | Unset):
            reason (None | str | Unset): Xero's reason, or ours, for the entry not being in Xero. `null` while waiting.
                Example: The document date cannot be before the period lock date..
            attempts (int | Unset): How many times a push has tried it.
            last_tried_at (datetime.datetime | None | Unset):
     """

    entry_id: None | UUID
    kind: str
    amount_ex_gst: str
    amount_gst: str
    amount_inc_gst: str
    currency: str
    state: XeroQueueEntryState
    end_user: None | str | Unset = UNSET
    end_user_name: None | str | Unset = UNSET
    direction: XeroQueueEntryDirection | Unset = UNSET
    description: None | str | Unset = UNSET
    invoice_number: None | str | Unset = UNSET
    credit_note_number: None | str | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    reason: None | str | Unset = UNSET
    attempts: int | Unset = UNSET
    last_tried_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        entry_id: None | str
        if isinstance(self.entry_id, UUID):
            entry_id = str(self.entry_id)
        else:
            entry_id = self.entry_id

        kind = self.kind

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        currency = self.currency

        state: str = self.state

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        invoice_number: None | str | Unset
        if isinstance(self.invoice_number, Unset):
            invoice_number = UNSET
        else:
            invoice_number = self.invoice_number

        credit_note_number: None | str | Unset
        if isinstance(self.credit_note_number, Unset):
            credit_note_number = UNSET
        else:
            credit_note_number = self.credit_note_number

        occurred_at: None | str | Unset
        if isinstance(self.occurred_at, Unset):
            occurred_at = UNSET
        elif isinstance(self.occurred_at, datetime.datetime):
            occurred_at = self.occurred_at.isoformat()
        else:
            occurred_at = self.occurred_at

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        attempts = self.attempts

        last_tried_at: None | str | Unset
        if isinstance(self.last_tried_at, Unset):
            last_tried_at = UNSET
        elif isinstance(self.last_tried_at, datetime.datetime):
            last_tried_at = self.last_tried_at.isoformat()
        else:
            last_tried_at = self.last_tried_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "entryId": entry_id,
            "kind": kind,
            "amountExGst": amount_ex_gst,
            "amountGst": amount_gst,
            "amountIncGst": amount_inc_gst,
            "currency": currency,
            "state": state,
        })
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if direction is not UNSET:
            field_dict["direction"] = direction
        if description is not UNSET:
            field_dict["description"] = description
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if credit_note_number is not UNSET:
            field_dict["creditNoteNumber"] = credit_note_number
        if occurred_at is not UNSET:
            field_dict["occurredAt"] = occurred_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if last_tried_at is not UNSET:
            field_dict["lastTriedAt"] = last_tried_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_entry_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                entry_id_type_0 = UUID(data)



                return entry_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        entry_id = _parse_entry_id(d.pop("entryId"))


        kind = d.pop("kind")

        amount_ex_gst = d.pop("amountExGst")

        amount_gst = d.pop("amountGst")

        amount_inc_gst = d.pop("amountIncGst")

        currency = d.pop("currency")

        state = check_xero_queue_entry_state(d.pop("state"))




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        _direction = d.pop("direction", UNSET)
        direction: XeroQueueEntryDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_xero_queue_entry_direction(_direction)




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_invoice_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber", UNSET))


        def _parse_credit_note_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credit_note_number = _parse_credit_note_number(d.pop("creditNoteNumber", UNSET))


        def _parse_occurred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)



                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurred_at = _parse_occurred_at(d.pop("occurredAt", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        attempts = d.pop("attempts", UNSET)

        def _parse_last_tried_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_tried_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_tried_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_tried_at = _parse_last_tried_at(d.pop("lastTriedAt", UNSET))


        xero_queue_entry = cls(
            entry_id=entry_id,
            kind=kind,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            currency=currency,
            state=state,
            end_user=end_user,
            end_user_name=end_user_name,
            direction=direction,
            description=description,
            invoice_number=invoice_number,
            credit_note_number=credit_note_number,
            occurred_at=occurred_at,
            reason=reason,
            attempts=attempts,
            last_tried_at=last_tried_at,
        )


        xero_queue_entry.additional_properties = d
        return xero_queue_entry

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
