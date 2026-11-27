from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_payment_status import check_retail_payment_status
from ..models.retail_payment_status import RetailPaymentStatus
from ..models.retail_payment_type import check_retail_payment_type
from ..models.retail_payment_type import RetailPaymentType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RetailPayment")



@_attrs_define
class RetailPayment:
    """ A payment applied to an end-user invoice. Money is a decimal dollar string.

        Attributes:
            id (str):
            type_ (RetailPaymentType):
            method (str): `recorded` for one you recorded; otherwise the gateway that took it. Example: recorded.
            status (RetailPaymentStatus):
            amount (str): The whole payment, inc. GST. Example: 49.95.
            applied_to_invoice (str): The part of it applied to this invoice. A payment can cover several invoices, oldest
                first. Example: 49.95.
            currency (str):  Example: AUD.
            reference (None | str | Unset):
            paid_on (datetime.date | None | Unset): The day it was paid, on your account's time zone.
     """

    id: str
    type_: RetailPaymentType
    method: str
    status: RetailPaymentStatus
    amount: str
    applied_to_invoice: str
    currency: str
    reference: None | str | Unset = UNSET
    paid_on: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_: str = self.type_

        method = self.method

        status: str = self.status

        amount = self.amount

        applied_to_invoice = self.applied_to_invoice

        currency = self.currency

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference

        paid_on: None | str | Unset
        if isinstance(self.paid_on, Unset):
            paid_on = UNSET
        elif isinstance(self.paid_on, datetime.date):
            paid_on = self.paid_on.isoformat()
        else:
            paid_on = self.paid_on


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "type": type_,
            "method": method,
            "status": status,
            "amount": amount,
            "appliedToInvoice": applied_to_invoice,
            "currency": currency,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if paid_on is not UNSET:
            field_dict["paidOn"] = paid_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = check_retail_payment_type(d.pop("type"))




        method = d.pop("method")

        status = check_retail_payment_status(d.pop("status"))




        amount = d.pop("amount")

        applied_to_invoice = d.pop("appliedToInvoice")

        currency = d.pop("currency")

        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        def _parse_paid_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_on_type_0 = datetime.date.fromisoformat(data)



                return paid_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        paid_on = _parse_paid_on(d.pop("paidOn", UNSET))


        retail_payment = cls(
            id=id,
            type_=type_,
            method=method,
            status=status,
            amount=amount,
            applied_to_invoice=applied_to_invoice,
            currency=currency,
            reference=reference,
            paid_on=paid_on,
        )


        retail_payment.additional_properties = d
        return retail_payment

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
