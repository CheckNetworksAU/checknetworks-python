from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_payment_event_data_source import check_webhook_payment_event_data_source
from ..models.webhook_payment_event_data_source import WebhookPaymentEventDataSource
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookPaymentEventData")



@_attrs_define
class WebhookPaymentEventData:
    """ 
        Attributes:
            payment_id (None | UUID): The payment's `id`, as `GET /account/payments` lists it. Null until the money is in.
                That means null on `payment.failed` and on a top-up.
            invoice_id (None | str): The `id` of the invoice this payment was applied to, as `GET /account/invoices` gives
                it. Null for a payment not made against an invoice. That means null on a top-up.
            invoice_number (None | str):  Example: INV-000123.
            amount (str): The amount charged, GST-inclusive, as a dollar string. A payment has no GST split of its own. The
                GST is on the invoices it pays. Example: 110.00.
            currency (str):  Example: AUD.
            gateway (None | str): The payment gateway that processed the charge. Example: ezidebit.
            source (WebhookPaymentEventDataSource): `charge` is a stored method charged against an invoice. `topup` is
                credit bought for the account, with no invoice behind it.
            failure_code (None | str): The gateway's decline, error or dishonour code. On `payment.failed` and
                `payment.reversed` only.
            failure_message (None | str): A reason a person can read. On `payment.failed` and `payment.reversed` only.
            amount_cents (int | Unset): Deprecated. Use `amount`. The charged amount in cents. We send it for one more
                release and then remove it.
     """

    payment_id: None | UUID
    invoice_id: None | str
    invoice_number: None | str
    amount: str
    currency: str
    gateway: None | str
    source: WebhookPaymentEventDataSource
    failure_code: None | str
    failure_message: None | str
    amount_cents: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        payment_id: None | str
        if isinstance(self.payment_id, UUID):
            payment_id = str(self.payment_id)
        else:
            payment_id = self.payment_id

        invoice_id: None | str
        invoice_id = self.invoice_id

        invoice_number: None | str
        invoice_number = self.invoice_number

        amount = self.amount

        currency = self.currency

        gateway: None | str
        gateway = self.gateway

        source: str = self.source

        failure_code: None | str
        failure_code = self.failure_code

        failure_message: None | str
        failure_message = self.failure_message

        amount_cents = self.amount_cents


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "paymentId": payment_id,
            "invoiceId": invoice_id,
            "invoiceNumber": invoice_number,
            "amount": amount,
            "currency": currency,
            "gateway": gateway,
            "source": source,
            "failureCode": failure_code,
            "failureMessage": failure_message,
        })
        if amount_cents is not UNSET:
            field_dict["amountCents"] = amount_cents

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_payment_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_id_type_0 = UUID(data)



                return payment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        payment_id = _parse_payment_id(d.pop("paymentId"))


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

        def _parse_gateway(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway = _parse_gateway(d.pop("gateway"))


        source = check_webhook_payment_event_data_source(d.pop("source"))




        def _parse_failure_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_code = _parse_failure_code(d.pop("failureCode"))


        def _parse_failure_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_message = _parse_failure_message(d.pop("failureMessage"))


        amount_cents = d.pop("amountCents", UNSET)

        webhook_payment_event_data = cls(
            payment_id=payment_id,
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            amount=amount,
            currency=currency,
            gateway=gateway,
            source=source,
            failure_code=failure_code,
            failure_message=failure_message,
            amount_cents=amount_cents,
        )


        webhook_payment_event_data.additional_properties = d
        return webhook_payment_event_data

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
