from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reverse_end_user_invoice_payment_response_200_result_invoice_status import check_reverse_end_user_invoice_payment_response_200_result_invoice_status
from ..models.reverse_end_user_invoice_payment_response_200_result_invoice_status import ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.retail_payment import RetailPayment





T = TypeVar("T", bound="ReverseEndUserInvoicePaymentResponse200Result")



@_attrs_define
class ReverseEndUserInvoicePaymentResponse200Result:
    """ 
        Attributes:
            payment (RetailPayment | Unset): A payment applied to an end-user invoice. Money is a decimal dollar string.
            amount_due (str | Unset): What is now owed on the invoice.
            invoice_status (ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus | Unset):
            duplicate (bool | Unset): True when it had already been reversed.
     """

    payment: RetailPayment | Unset = UNSET
    amount_due: str | Unset = UNSET
    invoice_status: ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus | Unset = UNSET
    duplicate: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.retail_payment import RetailPayment # noqa: PLC0415
        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        amount_due = self.amount_due

        invoice_status: str | Unset = UNSET
        if not isinstance(self.invoice_status, Unset):
            invoice_status = self.invoice_status


        duplicate = self.duplicate


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if payment is not UNSET:
            field_dict["payment"] = payment
        if amount_due is not UNSET:
            field_dict["amountDue"] = amount_due
        if invoice_status is not UNSET:
            field_dict["invoiceStatus"] = invoice_status
        if duplicate is not UNSET:
            field_dict["duplicate"] = duplicate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.retail_payment import RetailPayment # noqa: PLC0415
        d = dict(src_dict)
        _payment = d.pop("payment", UNSET)
        payment: RetailPayment | Unset
        if isinstance(_payment,  Unset):
            payment = UNSET
        else:
            payment = RetailPayment.from_dict(_payment)




        amount_due = d.pop("amountDue", UNSET)

        _invoice_status = d.pop("invoiceStatus", UNSET)
        invoice_status: ReverseEndUserInvoicePaymentResponse200ResultInvoiceStatus | Unset
        if isinstance(_invoice_status,  Unset):
            invoice_status = UNSET
        else:
            invoice_status = check_reverse_end_user_invoice_payment_response_200_result_invoice_status(_invoice_status)




        duplicate = d.pop("duplicate", UNSET)

        reverse_end_user_invoice_payment_response_200_result = cls(
            payment=payment,
            amount_due=amount_due,
            invoice_status=invoice_status,
            duplicate=duplicate,
        )


        reverse_end_user_invoice_payment_response_200_result.additional_properties = d
        return reverse_end_user_invoice_payment_response_200_result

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
