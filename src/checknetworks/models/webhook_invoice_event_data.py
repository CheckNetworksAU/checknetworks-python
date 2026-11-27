from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookInvoiceEventData")



@_attrs_define
class WebhookInvoiceEventData:
    """ 
        Attributes:
            invoice_id (str | Unset): The invoice's `id`, as `GET /account/invoices` gives it.
            invoice_number (str | Unset):  Example: INV-000123.
            total_ex_gst (str | Unset): The invoice's own charges without GST, as a dollar string. The same figure as
                `totalExGst` on `GET /account/invoices`. Example: 100.00.
            total_gst (str | Unset): The GST on those charges, as the invoice states it. Example: 10.00.
            total_inc_gst (str | Unset): The charges with GST. `totalExGst` plus `totalGst`. Example: 110.00.
            total_cents (int | Unset): Deprecated. Use `totalIncGst`. The invoice total in cents, including GST. We send it
                for one more release and then remove it.
            currency (str | Unset):  Example: AUD.
            issued_at (datetime.datetime | None | Unset):
            due_date (datetime.date | None | Unset):
            voided_at (datetime.datetime | Unset): When the invoice was cancelled. Present on `invoice.voided` only.
     """

    invoice_id: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    total_cents: int | Unset = UNSET
    currency: str | Unset = UNSET
    issued_at: datetime.datetime | None | Unset = UNSET
    due_date: datetime.date | None | Unset = UNSET
    voided_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number = self.invoice_number

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        total_cents = self.total_cents

        currency = self.currency

        issued_at: None | str | Unset
        if isinstance(self.issued_at, Unset):
            issued_at = UNSET
        elif isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        voided_at: str | Unset = UNSET
        if not isinstance(self.voided_at, Unset):
            voided_at = self.voided_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if total_cents is not UNSET:
            field_dict["totalCents"] = total_cents
        if currency is not UNSET:
            field_dict["currency"] = currency
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if voided_at is not UNSET:
            field_dict["voidedAt"] = voided_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        invoice_number = d.pop("invoiceNumber", UNSET)

        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        total_cents = d.pop("totalCents", UNSET)

        currency = d.pop("currency", UNSET)

        def _parse_issued_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_at_type_0 = datetime.datetime.fromisoformat(data)



                return issued_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        issued_at = _parse_issued_at(d.pop("issuedAt", UNSET))


        def _parse_due_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_date = _parse_due_date(d.pop("dueDate", UNSET))


        _voided_at = d.pop("voidedAt", UNSET)
        voided_at: datetime.datetime | Unset
        if isinstance(_voided_at,  Unset):
            voided_at = UNSET
        else:
            voided_at = datetime.datetime.fromisoformat(_voided_at)




        webhook_invoice_event_data = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            total_cents=total_cents,
            currency=currency,
            issued_at=issued_at,
            due_date=due_date,
            voided_at=voided_at,
        )


        webhook_invoice_event_data.additional_properties = d
        return webhook_invoice_event_data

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
