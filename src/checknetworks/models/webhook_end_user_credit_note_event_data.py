from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookEndUserCreditNoteEventData")



@_attrs_define
class WebhookEndUserCreditNoteEventData:
    """ 
        Attributes:
            credit_note_id (str): The credit note's `id` (a ULID), matching `GET /end-users/credit-notes/{id}`. Example:
                01jd3z8b2c4d6f8g0h2j4k6m8n.
            credit_note_number (str):  Example: CN-000045.
            end_user (None | str): The end user the credit note is for, by its number. Example: 100245.
            invoice_id (None | str): The `id` (a ULID) of the bill the credit note corrects, matching `GET /end-
                users/invoices/{id}`. Example: 01jd3z6r9k2m4n8p0q5s7t1v3w.
            invoice_number (None | str):  Example: INV-000123.
            total_ex_gst (str): The credit without GST, as a dollar string. Example: 20.00.
            total_gst (str): The GST credited. Example: 2.00.
            total_inc_gst (str): The credit with GST. `totalExGst` plus `totalGst`. Example: 22.00.
            currency (str):  Example: AUD.
            issued_at (datetime.datetime | None):
            reason (None | str | Unset): Why it was issued, as the credit note states it.
     """

    credit_note_id: str
    credit_note_number: str
    end_user: None | str
    invoice_id: None | str
    invoice_number: None | str
    total_ex_gst: str
    total_gst: str
    total_inc_gst: str
    currency: str
    issued_at: datetime.datetime | None
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        credit_note_id = self.credit_note_id

        credit_note_number = self.credit_note_number

        end_user: None | str
        end_user = self.end_user

        invoice_id: None | str
        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

        issued_at: None | str
        if isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "creditNoteId": credit_note_id,
            "creditNoteNumber": credit_note_number,
            "endUser": end_user,
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "totalExGst": total_ex_gst,
            "totalGst": total_gst,
            "totalIncGst": total_inc_gst,
            "currency": currency,
            "issuedAt": issued_at,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credit_note_id = d.pop("creditNoteId")

        credit_note_number = d.pop("creditNoteNumber")

        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_invoice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_id = _parse_invoice_id(d.pop("invoiceId"))


        def _parse_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber"))


        total_ex_gst = d.pop("totalExGst")

        total_gst = d.pop("totalGst")

        total_inc_gst = d.pop("totalIncGst")

        currency = d.pop("currency")

        def _parse_issued_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_at_type_0 = datetime.datetime.fromisoformat(data)



                return issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        issued_at = _parse_issued_at(d.pop("issuedAt"))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        webhook_end_user_credit_note_event_data = cls(
            credit_note_id=credit_note_id,
            credit_note_number=credit_note_number,
            end_user=end_user,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            issued_at=issued_at,
            reason=reason,
        )


        webhook_end_user_credit_note_event_data.additional_properties = d
        return webhook_end_user_credit_note_event_data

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
