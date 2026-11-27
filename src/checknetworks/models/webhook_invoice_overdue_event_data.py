from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_invoice_overdue_event_data_reminder_stage import check_webhook_invoice_overdue_event_data_reminder_stage
from ..models.webhook_invoice_overdue_event_data_reminder_stage import WebhookInvoiceOverdueEventDataReminderStage
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookInvoiceOverdueEventData")



@_attrs_define
class WebhookInvoiceOverdueEventData:
    """ 
        Attributes:
            invoice_id (str): The invoice's `id`, a ULID. It matches the /account/invoices endpoints. Example:
                01jd3z6r9k2m4n8p0q5s7t1v3w.
            invoice_number (str):  Example: INV-000123.
            amount_due (str): What the reminder asks you to pay on this invoice, GST-inclusive, as a dollar string. It is
                the amount due less anything held by an open dispute. Example: 110.00.
            currency (str):  Example: AUD.
            due_date (datetime.date | None):
            days_overdue (int | None): Days past the due date, on the Brisbane calendar. Example: 7.
            reminder_stage (WebhookInvoiceOverdueEventDataReminderStage): `reminder` is the first overdue notice. `warning`
                is the later notice that services may be suspended.
     """

    invoice_id: str
    invoice_number: str
    amount_due: str
    currency: str
    due_date: datetime.date | None
    days_overdue: int | None
    reminder_stage: WebhookInvoiceOverdueEventDataReminderStage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number = self.invoice_number

        amount_due = self.amount_due

        currency = self.currency

        due_date: None | str
        if isinstance(self.due_date, datetime.date):
            due_date = self.due_date.isoformat()
        else:
            due_date = self.due_date

        days_overdue: int | None
        days_overdue = self.days_overdue

        reminder_stage: str = self.reminder_stage


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "amountDue": amount_due,
            "currency": currency,
            "dueDate": due_date,
            "daysOverdue": days_overdue,
            "reminderStage": reminder_stage,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId")

        invoice_number = d.pop("invoiceNumber")

        amount_due = d.pop("amountDue")

        currency = d.pop("currency")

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


        def _parse_days_overdue(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        days_overdue = _parse_days_overdue(d.pop("daysOverdue"))


        reminder_stage = check_webhook_invoice_overdue_event_data_reminder_stage(d.pop("reminderStage"))




        webhook_invoice_overdue_event_data = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            amount_due=amount_due,
            currency=currency,
            due_date=due_date,
            days_overdue=days_overdue,
            reminder_stage=reminder_stage,
        )


        webhook_invoice_overdue_event_data.additional_properties = d
        return webhook_invoice_overdue_event_data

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
