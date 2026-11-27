from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.credit_end_user_invoice_response_202_result_status import check_credit_end_user_invoice_response_202_result_status
from ..models.credit_end_user_invoice_response_202_result_status import CreditEndUserInvoiceResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreditEndUserInvoiceResponse202Result")



@_attrs_define
class CreditEndUserInvoiceResponse202Result:
    """ 
        Attributes:
            invoice_id (str | Unset):
            status (CreditEndUserInvoiceResponse202ResultStatus | Unset):
            amount (str | Unset):
            currency (str | Unset):
     """

    invoice_id: str | Unset = UNSET
    status: CreditEndUserInvoiceResponse202ResultStatus | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        amount = self.amount

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if status is not UNSET:
            field_dict["status"] = status
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        _status = d.pop("status", UNSET)
        status: CreditEndUserInvoiceResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_credit_end_user_invoice_response_202_result_status(_status)




        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        credit_end_user_invoice_response_202_result = cls(
            invoice_id=invoice_id,
            status=status,
            amount=amount,
            currency=currency,
        )


        credit_end_user_invoice_response_202_result.additional_properties = d
        return credit_end_user_invoice_response_202_result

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
