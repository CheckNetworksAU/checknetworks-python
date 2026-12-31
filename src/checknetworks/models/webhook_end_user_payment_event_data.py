from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_end_user_payment_event_data_source import check_webhook_end_user_payment_event_data_source
from ..models.webhook_end_user_payment_event_data_source import WebhookEndUserPaymentEventDataSource
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookEndUserPaymentEventData")



@_attrs_define
class WebhookEndUserPaymentEventData:
    """ 
        Attributes:
            end_user (None | str): The end user the payment is from, by its number. Example: 100245.
            end_user_external_ref (None | str): Your own reference for that end user, as its `externalRef` reads. Null when
                you have set none. Example: CRM-CUST-7781.
            invoice_id (None | str): The `id` of the bill the payment was made for, matching `GET /end-users/invoices/{id}`.
                Null when it was for no one bill, such as a top-up. Payments settle an end user's bills oldest first, so this
                may not be the only bill it pays. Example: 01jd3z6r9k2m4n8p0q5s7t1v3w.
            invoice_number (None | str):  Example: INV-000123.
            amount (str): The amount paid, or the amount that could not be taken, with GST, as a dollar string. Example:
                90.00.
            currency (str):  Example: AUD.
            source (WebhookEndUserPaymentEventDataSource): Where the payment came from. `autopay` is an automatic payment,
                `online` a bill paid in the end-user portal, `topup` credit the end user added with no bill, `gatewayDashboard`
                a payment you took in your gateway's own dashboard, and `recorded` one you recorded in the portal or by API. On
                a failed payment it is `autopay`, or `recorded` for one you recorded and then reversed.
            payment_id (UUID | Unset): The payment's `id`, as `GET /end-users/invoices/{invoiceId}/payments` lists it. On
                `endUser.payment.received` only.
            paid_at (datetime.datetime | Unset): When the money was received. A payment you recorded has the day you gave.
                On `endUser.payment.received` only.
            reason (None | str | Unset): Why the payment failed, in words you can show the end user. Null when the payment
                provider gave no reason. On `endUser.payment.failed` only. Example: There were not enough funds to cover the
                payment..
            failed_at (datetime.datetime | Unset): When we recorded the failure. A direct debit can bounce days after it was
                sent. On `endUser.payment.failed` only.
     """

    end_user: None | str
    end_user_external_ref: None | str
    invoice_id: None | str
    invoice_number: None | str
    amount: str
    currency: str
    source: WebhookEndUserPaymentEventDataSource
    payment_id: UUID | Unset = UNSET
    paid_at: datetime.datetime | Unset = UNSET
    reason: None | str | Unset = UNSET
    failed_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user: None | str
        end_user = self.end_user

        end_user_external_ref: None | str
        end_user_external_ref = self.end_user_external_ref

        invoice_id: None | str
        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        amount = self.amount

        currency = self.currency

        source: str = self.source

        payment_id: str | Unset = UNSET
        if not isinstance(self.payment_id, Unset):
            payment_id = str(self.payment_id)

        paid_at: str | Unset = UNSET
        if not isinstance(self.paid_at, Unset):
            paid_at = self.paid_at.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        failed_at: str | Unset = UNSET
        if not isinstance(self.failed_at, Unset):
            failed_at = self.failed_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "endUserExternalRef": end_user_external_ref,
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "amount": amount,
            "currency": currency,
            "source": source,
        })
        if payment_id is not UNSET:
            field_dict["paymentId"] = payment_id
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if failed_at is not UNSET:
            field_dict["failedAt"] = failed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        amount = d.pop("amount")

        currency = d.pop("currency")

        source = check_webhook_end_user_payment_event_data_source(d.pop("source"))




        _payment_id = d.pop("paymentId", UNSET)
        payment_id: UUID | Unset
        if isinstance(_payment_id,  Unset):
            payment_id = UNSET
        else:
            payment_id = UUID(_payment_id)




        _paid_at = d.pop("paidAt", UNSET)
        paid_at: datetime.datetime | Unset
        if isinstance(_paid_at,  Unset):
            paid_at = UNSET
        else:
            paid_at = datetime.datetime.fromisoformat(_paid_at)




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _failed_at = d.pop("failedAt", UNSET)
        failed_at: datetime.datetime | Unset
        if isinstance(_failed_at,  Unset):
            failed_at = UNSET
        else:
            failed_at = datetime.datetime.fromisoformat(_failed_at)




        webhook_end_user_payment_event_data = cls(
            end_user=end_user,
            end_user_external_ref=end_user_external_ref,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            amount=amount,
            currency=currency,
            source=source,
            payment_id=payment_id,
            paid_at=paid_at,
            reason=reason,
            failed_at=failed_at,
        )


        webhook_end_user_payment_event_data.additional_properties = d
        return webhook_end_user_payment_event_data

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
