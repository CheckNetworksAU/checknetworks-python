from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.billing_payment_status import BillingPaymentStatus
from ..models.billing_payment_status import check_billing_payment_status
from ..models.billing_payment_type import BillingPaymentType
from ..models.billing_payment_type import check_billing_payment_type
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.billing_payment_invoices_item import BillingPaymentInvoicesItem





T = TypeVar("T", bound="BillingPayment")



@_attrs_define
class BillingPayment:
    """ A payment we received on your account, with the invoices it settled.

        Attributes:
            id (UUID | Unset): The payment's id, as the `payment.*` webhook events name it in `paymentId`. It is opaque.
                Compare it, never parse it.
            created_at (datetime.datetime | None | Unset): When the payment was recorded, in UTC.
            updated_at (datetime.datetime | None | Unset): When the payment last changed, such as by a reversal, in UTC.
            type_ (BillingPaymentType | Unset): Always `payment`. Invoice rows have `type` `invoice` and credit-note rows
                have `type` `credit_note`. `amount` is unsigned. Treat a payment as a credit by its `type`, not its sign.
            status (BillingPaymentStatus | Unset): `applied` once the payment is on your account. `reversed` when your bank
                later dishonoured it and we took the amount back off.
            amount (str | Unset): The payment in dollars, as a decimal string with two decimals. A payment has no GST of its
                own. It pays invoices whose totals include GST, so read it as GST-inclusive. Example: 1250.00.
            currency (str | Unset): The currency of the payment. Example: AUD.
            method (str | Unset): How it was paid. For a payment our billing team recorded, this is `bank_transfer`, `bpay`,
                `cheque`, `cash`, `offset` or `other`. Otherwise it is the direct-debit gateway that reported the payment.
                Example: bank_transfer.
            reference (None | str | Unset): The payment reference as it reached us, if any.
            paid_at (datetime.datetime | None | Unset): The payment's value date.
            invoices (list[BillingPaymentInvoicesItem] | Unset): The invoices this payment settled, oldest first, and how
                much of each.
            receipt_href (str | Unset): Our receipt for this payment as a PDF (Get Payment Receipt).
     """

    id: UUID | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    type_: BillingPaymentType | Unset = UNSET
    status: BillingPaymentStatus | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    method: str | Unset = UNSET
    reference: None | str | Unset = UNSET
    paid_at: datetime.datetime | None | Unset = UNSET
    invoices: list[BillingPaymentInvoicesItem] | Unset = UNSET
    receipt_href: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.billing_payment_invoices_item import BillingPaymentInvoicesItem # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        amount = self.amount

        currency = self.currency

        method = self.method

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        elif isinstance(self.paid_at, datetime.datetime):
            paid_at = self.paid_at.isoformat()
        else:
            paid_at = self.paid_at

        invoices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = []
            for invoices_item_data in self.invoices:
                invoices_item = invoices_item_data.to_dict()
                invoices.append(invoices_item)



        receipt_href = self.receipt_href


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
        if status is not UNSET:
            field_dict["status"] = status
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if method is not UNSET:
            field_dict["method"] = method
        if reference is not UNSET:
            field_dict["reference"] = reference
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if receipt_href is not UNSET:
            field_dict["receiptHref"] = receipt_href

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.billing_payment_invoices_item import BillingPaymentInvoicesItem # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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
        type_: BillingPaymentType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_billing_payment_type(_type_)




        _status = d.pop("status", UNSET)
        status: BillingPaymentStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_billing_payment_status(_status)




        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        method = d.pop("method", UNSET)

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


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


        _invoices = d.pop("invoices", UNSET)
        invoices: list[BillingPaymentInvoicesItem] | Unset = UNSET
        if _invoices is not UNSET:
            invoices = []
            for invoices_item_data in _invoices:
                invoices_item = BillingPaymentInvoicesItem.from_dict(invoices_item_data)



                invoices.append(invoices_item)


        receipt_href = d.pop("receiptHref", UNSET)

        billing_payment = cls(
            id=id,
            created_at=created_at,
            updated_at=updated_at,
            type_=type_,
            status=status,
            amount=amount,
            currency=currency,
            method=method,
            reference=reference,
            paid_at=paid_at,
            invoices=invoices,
            receipt_href=receipt_href,
        )


        billing_payment.additional_properties = d
        return billing_payment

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
