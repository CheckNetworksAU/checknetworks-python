from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetEndUserInvoiceCreditableResponse200Result")



@_attrs_define
class GetEndUserInvoiceCreditableResponse200Result:
    """ 
        Attributes:
            invoice_id (str | Unset):
            creditable (str | Unset): Inc. GST. Example: 49.95.
            currency (str | Unset):
     """

    invoice_id: str | Unset = UNSET
    creditable: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        creditable = self.creditable

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if creditable is not UNSET:
            field_dict["creditable"] = creditable
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        creditable = d.pop("creditable", UNSET)

        currency = d.pop("currency", UNSET)

        get_end_user_invoice_creditable_response_200_result = cls(
            invoice_id=invoice_id,
            creditable=creditable,
            currency=currency,
        )


        get_end_user_invoice_creditable_response_200_result.additional_properties = d
        return get_end_user_invoice_creditable_response_200_result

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
