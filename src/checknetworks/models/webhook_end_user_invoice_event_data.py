from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="WebhookEndUserInvoiceEventData")



@_attrs_define
class WebhookEndUserInvoiceEventData:
    """ 
        Attributes:
            invoice_id (str): The bill's `id` (a ULID), matching `GET /end-users/invoices/{id}`. Example:
                01jd3z6r9k2m4n8p0q5s7t1v3w.
            invoice_number (None | str):  Example: INV-000123.
            end_user (None | str): The end user the bill is for, by its number. Example: 100245.
            end_user_external_ref (None | str): Your own reference for that end user, as its `externalRef` reads. Null when
                you have set none. Example: CRM-CUST-7781.
            total_ex_gst (str): The bill's new charges without GST, as a dollar string. Example: 81.82.
            total_gst (str): The GST on the bill. Example: 8.18.
            total_inc_gst (str): The bill's new charges with GST. `totalExGst` plus `totalGst`. Example: 90.00.
            currency (str):  Example: AUD.
            period_start (datetime.date | None): The first day the bill covers.
            period_end (datetime.date | None): The last day the bill covers.
            issued_at (datetime.datetime | None):
            due_date (datetime.date | None): The day the bill is due. A later change to the due date sends no event.
     """

    invoice_id: str
    invoice_number: None | str
    end_user: None | str
    end_user_external_ref: None | str
    total_ex_gst: str
    total_gst: str
    total_inc_gst: str
    currency: str
    period_start: datetime.date | None
    period_end: datetime.date | None
    issued_at: datetime.datetime | None
    due_date: datetime.date | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        end_user: None | str
        end_user = self.end_user

        end_user_external_ref: None | str
        end_user_external_ref = self.end_user_external_ref

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

        period_start: None | str
        if isinstance(self.period_start, datetime.date):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str
        if isinstance(self.period_end, datetime.date):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

        issued_at: None | str
        if isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        due_date: None | str
        if isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "endUser": end_user,
            "endUserExternalRef": end_user_external_ref,
            "totalExGst": total_ex_gst,
            "totalGst": total_gst,
            "totalIncGst": total_inc_gst,
            "currency": currency,
            "periodStart": period_start,
            "periodEnd": period_end,
            "issuedAt": issued_at,
            "dueDate": due_date,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId")

        def _parse_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_number = _parse_invoice_number(d.pop("invoiceNumber"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_end_user_external_ref(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user_external_ref = _parse_end_user_external_ref(d.pop("endUserExternalRef"))


        total_ex_gst = d.pop("totalExGst")

        total_gst = d.pop("totalGst")

        total_inc_gst = d.pop("totalIncGst")

        currency = d.pop("currency")

        def _parse_period_start(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.date.fromisoformat(data)



                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        period_start = _parse_period_start(d.pop("periodStart"))


        def _parse_period_end(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.date.fromisoformat(data)



                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        period_end = _parse_period_end(d.pop("periodEnd"))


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


        def _parse_due_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_date_type_0 = datetime.date.fromisoformat(data)



                return due_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        due_date = _parse_due_date(d.pop("dueDate"))


        webhook_end_user_invoice_event_data = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            end_user=end_user,
            end_user_external_ref=end_user_external_ref,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            period_start=period_start,
            period_end=period_end,
            issued_at=issued_at,
            due_date=due_date,
        )


        webhook_end_user_invoice_event_data.additional_properties = d
        return webhook_end_user_invoice_event_data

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
