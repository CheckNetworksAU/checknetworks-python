from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_invoice_advance_bill_type_1 import check_retail_invoice_advance_bill_type_1
from ..models.retail_invoice_advance_bill_type_1 import RetailInvoiceAdvanceBillType1
from ..models.retail_invoice_advance_bill_type_2_type_1 import check_retail_invoice_advance_bill_type_2_type_1
from ..models.retail_invoice_advance_bill_type_2_type_1 import RetailInvoiceAdvanceBillType2Type1
from ..models.retail_invoice_advance_bill_type_3_type_1 import check_retail_invoice_advance_bill_type_3_type_1
from ..models.retail_invoice_advance_bill_type_3_type_1 import RetailInvoiceAdvanceBillType3Type1
from ..models.retail_invoice_status import check_retail_invoice_status
from ..models.retail_invoice_status import RetailInvoiceStatus
from ..models.retail_invoice_type import check_retail_invoice_type
from ..models.retail_invoice_type import RetailInvoiceType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.retail_invoice_lines_item import RetailInvoiceLinesItem





T = TypeVar("T", bound="RetailInvoice")



@_attrs_define
class RetailInvoice:
    """ An invoice you issued to one of your end users. It is never one of the invoices we issue to you. Those are on
    `/account/invoices`. Money is a decimal dollar string, each amount as ex-GST, GST and inc-GST.

        Attributes:
            id (str):  Example: 01jd3z6r9k2m4n8p0q5s7t1v3w.
            type_ (RetailInvoiceType):
            invoice_number (str):  Example: R-000412.
            end_user (str): The end user's number. Example: 482113.
            status (RetailInvoiceStatus): `overdue` is issued and past its due date. One past its due date that is waiting
                for the end user's automatic payment, taken no sooner than 10 working days after issue, is `unpaid` until that
                day has passed. `held` only on a final invoice that answered held for approval. The lists never carry a held
                invoice. See `/end-users/invoice-approvals`.
            total_ex_gst (str):  Example: 45.41.
            total_gst (str):  Example: 4.54.
            total_inc_gst (str):  Example: 49.95.
            amount_paid (str): What has been paid against this invoice, inc. GST. Example: 0.00.
            amount_due (str): What is still owed on it, inc. GST. Example: 49.95.
            currency (str):  Example: AUD.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user_name (None | str | Unset):
            final (bool | Unset): True on an end user's final invoice.
            advance_bill (None | RetailInvoiceAdvanceBillType1 | RetailInvoiceAdvanceBillType2Type1 |
                RetailInvoiceAdvanceBillType3Type1 | Unset): Set on a bill for fees in advance only, sent between two of the end
                user's usual bills. `first` is their first bill, sent when their billing starts on a day of their own. `added`
                charges a service added between two bills. Null on every other invoice. A period can have such a bill as well as
                its own invoice, with the same `periodStart` and `periodEnd`, so don't key an invoice by its period.
            period_start (datetime.date | None | Unset): The first day of the billing period. It is the 1st of a month, or
                the end user's own billing day.
            period_end (datetime.date | None | Unset):
            issued_at (datetime.datetime | None | Unset):
            due_date (datetime.date | None | Unset):
            paid_at (datetime.datetime | None | Unset):
            reminders_paused_until (datetime.date | None | Unset): While payment reminders on this invoice are paused, the
                day they start again.
            reminders_pause_reason (None | str | Unset): The reason given for the pause. On the single invoice only.
            lines (list[RetailInvoiceLinesItem] | Unset): On the single invoice only.
     """

    id: str
    type_: RetailInvoiceType
    invoice_number: str
    end_user: str
    status: RetailInvoiceStatus
    total_ex_gst: str
    total_gst: str
    total_inc_gst: str
    amount_paid: str
    amount_due: str
    currency: str
    brand: None | Unset | UUID = UNSET
    end_user_name: None | str | Unset = UNSET
    final: bool | Unset = UNSET
    advance_bill: None | RetailInvoiceAdvanceBillType1 | RetailInvoiceAdvanceBillType2Type1 | RetailInvoiceAdvanceBillType3Type1 | Unset = UNSET
    period_start: datetime.date | None | Unset = UNSET
    period_end: datetime.date | None | Unset = UNSET
    issued_at: datetime.datetime | None | Unset = UNSET
    due_date: datetime.date | None | Unset = UNSET
    paid_at: datetime.datetime | None | Unset = UNSET
    reminders_paused_until: datetime.date | None | Unset = UNSET
    reminders_pause_reason: None | str | Unset = UNSET
    lines: list[RetailInvoiceLinesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_invoice_lines_item import RetailInvoiceLinesItem # noqa: PLC0415
        id = self.id

        type_: str = self.type_

        invoice_number = self.invoice_number

        end_user = self.end_user

        status: str = self.status

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        amount_paid = self.amount_paid

        amount_due = self.amount_due

        currency = self.currency

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user_name: None | str | Unset
        if isinstance(self.end_user_name, Unset):
            end_user_name = UNSET
        else:
            end_user_name = self.end_user_name

        final = self.final

        advance_bill: None | str | Unset
        if isinstance(self.advance_bill, Unset):
            advance_bill = UNSET
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        elif isinstance(self.advance_bill, str):
            advance_bill = self.advance_bill
        else:
            advance_bill = self.advance_bill

        period_start: None | str | Unset
        if isinstance(self.period_start, Unset):
            period_start = UNSET
        elif isinstance(self.period_start, datetime.date):
            period_start = self.period_start.isoformat()
        else:
            period_start = self.period_start

        period_end: None | str | Unset
        if isinstance(self.period_end, Unset):
            period_end = UNSET
        elif isinstance(self.period_end, datetime.date):
            period_end = self.period_end.isoformat()
        else:
            period_end = self.period_end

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

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        elif isinstance(self.paid_at, datetime.datetime):
            paid_at = self.paid_at.isoformat()
        else:
            paid_at = self.paid_at

        reminders_paused_until: None | str | Unset
        if isinstance(self.reminders_paused_until, Unset):
            reminders_paused_until = UNSET
        elif isinstance(self.reminders_paused_until, datetime.date):
            reminders_paused_until = self.reminders_paused_until.isoformat()
        else:
            reminders_paused_until = self.reminders_paused_until

        reminders_pause_reason: None | str | Unset
        if isinstance(self.reminders_pause_reason, Unset):
            reminders_pause_reason = UNSET
        else:
            reminders_pause_reason = self.reminders_pause_reason

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "invoiceNumber": invoice_number,
            "endUser": end_user,
            "status": status,
            "totalExGst": total_ex_gst,
            "totalGst": total_gst,
            "totalIncGst": total_inc_gst,
            "amountPaid": amount_paid,
            "amountDue": amount_due,
            "currency": currency,
        })
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name
        if final is not UNSET:
            field_dict["final"] = final
        if advance_bill is not UNSET:
            field_dict["advanceBill"] = advance_bill
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if reminders_paused_until is not UNSET:
            field_dict["remindersPausedUntil"] = reminders_paused_until
        if reminders_pause_reason is not UNSET:
            field_dict["remindersPauseReason"] = reminders_pause_reason
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retail_invoice_lines_item import RetailInvoiceLinesItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        type_ = check_retail_invoice_type(d.pop("type"))




        invoice_number = d.pop("invoiceNumber")

        end_user = d.pop("endUser")

        status = check_retail_invoice_status(d.pop("status"))




        total_ex_gst = d.pop("totalExGst")

        total_gst = d.pop("totalGst")

        total_inc_gst = d.pop("totalIncGst")

        amount_paid = d.pop("amountPaid")

        amount_due = d.pop("amountDue")

        currency = d.pop("currency")

        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_end_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user_name = _parse_end_user_name(d.pop("endUserName", UNSET))


        final = d.pop("final", UNSET)

        def _parse_advance_bill(data: object) -> None | RetailInvoiceAdvanceBillType1 | RetailInvoiceAdvanceBillType2Type1 | RetailInvoiceAdvanceBillType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_1 = check_retail_invoice_advance_bill_type_1(data)



                return advance_bill_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_2_type_1 = check_retail_invoice_advance_bill_type_2_type_1(data)



                return advance_bill_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                advance_bill_type_3_type_1 = check_retail_invoice_advance_bill_type_3_type_1(data)



                return advance_bill_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RetailInvoiceAdvanceBillType1 | RetailInvoiceAdvanceBillType2Type1 | RetailInvoiceAdvanceBillType3Type1 | Unset, data)

        advance_bill = _parse_advance_bill(d.pop("advanceBill", UNSET))


        def _parse_period_start(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_start_type_0 = datetime.date.fromisoformat(data)



                return period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_start = _parse_period_start(d.pop("periodStart", UNSET))


        def _parse_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_end_type_0 = datetime.date.fromisoformat(data)



                return period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        period_end = _parse_period_end(d.pop("periodEnd", UNSET))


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


        def _parse_paid_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_at_type_0 = datetime.datetime.fromisoformat(data)



                return paid_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paid_at = _parse_paid_at(d.pop("paidAt", UNSET))


        def _parse_reminders_paused_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reminders_paused_until_type_0 = datetime.date.fromisoformat(data)



                return reminders_paused_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        reminders_paused_until = _parse_reminders_paused_until(d.pop("remindersPausedUntil", UNSET))


        def _parse_reminders_pause_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reminders_pause_reason = _parse_reminders_pause_reason(d.pop("remindersPauseReason", UNSET))


        _lines = d.pop("lines", UNSET)
        lines: list[RetailInvoiceLinesItem] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = RetailInvoiceLinesItem.from_dict(lines_item_data)



                lines.append(lines_item)


        retail_invoice = cls(
            id=id,
            type_=type_,
            invoice_number=invoice_number,
            end_user=end_user,
            status=status,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            amount_paid=amount_paid,
            amount_due=amount_due,
            currency=currency,
            brand=brand,
            end_user_name=end_user_name,
            final=final,
            advance_bill=advance_bill,
            period_start=period_start,
            period_end=period_end,
            issued_at=issued_at,
            due_date=due_date,
            paid_at=paid_at,
            reminders_paused_until=reminders_paused_until,
            reminders_pause_reason=reminders_pause_reason,
            lines=lines,
        )


        retail_invoice.additional_properties = d
        return retail_invoice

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
