from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_invoice_status import BillingInvoiceStatus
from ..models.billing_invoice_status import check_billing_invoice_status
from ..models.billing_invoice_type import BillingInvoiceType
from ..models.billing_invoice_type import check_billing_invoice_type
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.billing_invoice_line import BillingInvoiceLine
  from ..models.invoice_group_section import InvoiceGroupSection
  from ..models.payment_charge import PaymentCharge





T = TypeVar("T", bound="GetInvoiceResponse200Result")



@_attrs_define
class GetInvoiceResponse200Result:
    """ 
        Attributes:
            id (str | Unset): The invoice's id, as `GET /account/invoices/{invoiceId}` takes it. It is opaque. Compare it,
                never parse it. Example: 01jd3z6r9k2m4n8p0q5s7t1v3w.
            created_at (datetime.datetime | None | Unset): When the invoice was created, in UTC.
            updated_at (datetime.datetime | None | Unset): When the invoice last changed, in UTC.
            type_ (BillingInvoiceType | Unset): Always `invoice`. It matches the `type` field on `/account/credit-notes`
                rows, so you can tell the two apart.
            invoice_number (str | Unset):  Example: INV-000123.
            status (BillingInvoiceStatus | Unset):
            total (str | Unset): This invoice's new charges with GST. Deprecated. Read `totalIncGst`. Example: 110.00.
            total_ex_gst (str | Unset): This invoice's new charges without GST. Example: 100.00.
            total_gst (str | Unset): The GST on this invoice's new charges. Example: 10.00.
            total_inc_gst (str | Unset): This invoice's new charges with GST. Example: 110.00.
            currency (str | Unset): The currency of the invoice amounts. Example: AUD.
            period_start (datetime.date | None | Unset): The first day of the period the invoice bills.
            period_end (datetime.date | None | Unset): The last day of the period the invoice bills.
            previous_balance (str | Unset): The balance carried onto this invoice from before it, with GST, as the invoice
                prints it. Example: 0.00.
            amount_paid (str | Unset): The payments applied to this invoice so far, with GST, as the portal's invoice page
                lists them. Example: 50.00.
            amount_due (str | Unset): What is still owed now for this invoice's own charges, with GST. An older unpaid
                invoice is not in it. `0.00` once it is paid or void. A part-paid invoice shows what is left. Example: 60.00.
            amount_disputed (str | Unset): The part of `amountDue` an open dispute holds off collection and reminders, with
                GST. `0.00` when nothing is disputed. Example: 0.00.
            due_date (datetime.date | None | Unset):
            issued_at (datetime.datetime | None | Unset):
            paid_at (datetime.datetime | None | Unset): The date the invoice settled. `null` while any amount is still
                outstanding. It is cleared again if a payment is later dishonoured and the invoice reopens. It is the settlement
                date of the payment that closed the invoice, not the time we recorded it.
            tax (str | Unset): The GST on this invoice's new charges. Deprecated, so read `totalGst`. Example: 10.00.
            amount_in_flight (str | Unset): The card and direct debit charges on this invoice still processing, with GST.
                They are not in your balance yet. `0.00` once each settles or fails. Example: 0.00.
            charges (list[PaymentCharge] | Unset): Every card and direct debit charge on this invoice, newest first.
            line_items (list[BillingInvoiceLine] | Unset):
            invoice_groups (list[InvoiceGroupSection] | Unset): The invoice's group sections as issued, in name order with
                Other last. Each has its PO, cost centre and subtotal. Empty when no line carries a group, label, PO or cost
                centre.
     """

    id: str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    type_: BillingInvoiceType | Unset = UNSET
    invoice_number: str | Unset = UNSET
    status: BillingInvoiceStatus | Unset = UNSET
    total: str | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    period_start: datetime.date | None | Unset = UNSET
    period_end: datetime.date | None | Unset = UNSET
    previous_balance: str | Unset = UNSET
    amount_paid: str | Unset = UNSET
    amount_due: str | Unset = UNSET
    amount_disputed: str | Unset = UNSET
    due_date: datetime.date | None | Unset = UNSET
    issued_at: datetime.datetime | None | Unset = UNSET
    paid_at: datetime.datetime | None | Unset = UNSET
    tax: str | Unset = UNSET
    amount_in_flight: str | Unset = UNSET
    charges: list[PaymentCharge] | Unset = UNSET
    line_items: list[BillingInvoiceLine] | Unset = UNSET
    invoice_groups: list[InvoiceGroupSection] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_invoice_line import BillingInvoiceLine # noqa: PLC0415
        from ..models.invoice_group_section import InvoiceGroupSection # noqa: PLC0415
        from ..models.payment_charge import PaymentCharge # noqa: PLC0415
        id = self.id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        invoice_number = self.invoice_number

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        total = self.total

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency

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

        previous_balance = self.previous_balance

        amount_paid = self.amount_paid

        amount_due = self.amount_due

        amount_disputed = self.amount_disputed

        due_date: None | str | Unset
        if isinstance(self.due_date, Unset):
            due_date = UNSET
        elif isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        issued_at: None | str | Unset
        if isinstance(self.issued_at, Unset):
            issued_at = UNSET
        elif isinstance(self.issued_at, datetime.datetime):
            issued_at = self.issued_at.isoformat()
        else:
            issued_at = self.issued_at

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        elif isinstance(self.paid_at, datetime.datetime):
            paid_at = self.paid_at.isoformat()
        else:
            paid_at = self.paid_at

        tax = self.tax

        amount_in_flight = self.amount_in_flight

        charges: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.charges, Unset):
            charges = []
            for charges_item_data in self.charges:
                charges_item = charges_item_data.to_dict()
                charges.append(charges_item)



        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)



        invoice_groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invoice_groups, Unset):
            invoice_groups = []
            for invoice_groups_item_data in self.invoice_groups:
                invoice_groups_item = invoice_groups_item_data.to_dict()
                invoice_groups.append(invoice_groups_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if type_ is not UNSET:
            field_dict["type"] = type_
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if status is not UNSET:
            field_dict["status"] = status
        if total is not UNSET:
            field_dict["total"] = total
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if previous_balance is not UNSET:
            field_dict["previousBalance"] = previous_balance
        if amount_paid is not UNSET:
            field_dict["amountPaid"] = amount_paid
        if amount_due is not UNSET:
            field_dict["amountDue"] = amount_due
        if amount_disputed is not UNSET:
            field_dict["amountDisputed"] = amount_disputed
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if tax is not UNSET:
            field_dict["tax"] = tax
        if amount_in_flight is not UNSET:
            field_dict["amountInFlight"] = amount_in_flight
        if charges is not UNSET:
            field_dict["charges"] = charges
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if invoice_groups is not UNSET:
            field_dict["invoiceGroups"] = invoice_groups

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_invoice_line import BillingInvoiceLine # noqa: PLC0415
        from ..models.invoice_group_section import InvoiceGroupSection # noqa: PLC0415
        from ..models.payment_charge import PaymentCharge # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: BillingInvoiceType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_billing_invoice_type(_type_)




        invoice_number = d.pop("invoiceNumber", UNSET)

        _status = d.pop("status", UNSET)
        status: BillingInvoiceStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_billing_invoice_status(_status)




        total = d.pop("total", UNSET)

        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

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


        previous_balance = d.pop("previousBalance", UNSET)

        amount_paid = d.pop("amountPaid", UNSET)

        amount_due = d.pop("amountDue", UNSET)

        amount_disputed = d.pop("amountDisputed", UNSET)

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


        tax = d.pop("tax", UNSET)

        amount_in_flight = d.pop("amountInFlight", UNSET)

        _charges = d.pop("charges", UNSET)
        charges: list[PaymentCharge] | Unset = UNSET
        if _charges is not UNSET:
            charges = []
            for charges_item_data in _charges:
                charges_item = PaymentCharge.from_dict(charges_item_data)



                charges.append(charges_item)


        _line_items = d.pop("lineItems", UNSET)
        line_items: list[BillingInvoiceLine] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = BillingInvoiceLine.from_dict(line_items_item_data)



                line_items.append(line_items_item)


        _invoice_groups = d.pop("invoiceGroups", UNSET)
        invoice_groups: list[InvoiceGroupSection] | Unset = UNSET
        if _invoice_groups is not UNSET:
            invoice_groups = []
            for invoice_groups_item_data in _invoice_groups:
                invoice_groups_item = InvoiceGroupSection.from_dict(invoice_groups_item_data)



                invoice_groups.append(invoice_groups_item)


        get_invoice_response_200_result = cls(
            id=id,
            created_at=created_at,
            updated_at=updated_at,
            type_=type_,
            invoice_number=invoice_number,
            status=status,
            total=total,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
            period_start=period_start,
            period_end=period_end,
            previous_balance=previous_balance,
            amount_paid=amount_paid,
            amount_due=amount_due,
            amount_disputed=amount_disputed,
            due_date=due_date,
            issued_at=issued_at,
            paid_at=paid_at,
            tax=tax,
            amount_in_flight=amount_in_flight,
            charges=charges,
            line_items=line_items,
            invoice_groups=invoice_groups,
        )


        get_invoice_response_200_result.additional_properties = d
        return get_invoice_response_200_result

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
