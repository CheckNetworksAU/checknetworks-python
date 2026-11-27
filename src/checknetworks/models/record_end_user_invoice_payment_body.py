from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RecordEndUserInvoicePaymentBody")



@_attrs_define
class RecordEndUserInvoicePaymentBody:
    """ 
        Attributes:
            amount (str): Inc. GST, as a dollar string. Example: 49.95.
            paid_on (datetime.date): The day the money was received: today or earlier, on
                Brisbane's calendar. A later day is refused with a 422 on
                `paidOn`.
            reference (None | str | Unset):
     """

    amount: str
    paid_on: datetime.date
    reference: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        paid_on = self.paid_on.isoformat()

        reference: None | str | Unset
        if isinstance(self.reference, Unset):
            reference = UNSET
        else:
            reference = self.reference


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amount": amount,
            "paidOn": paid_on,
        })
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        paid_on = datetime.date.fromisoformat(d.pop("paidOn"))




        def _parse_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference = _parse_reference(d.pop("reference", UNSET))


        record_end_user_invoice_payment_body = cls(
            amount=amount,
            paid_on=paid_on,
            reference=reference,
        )


        record_end_user_invoice_payment_body.additional_properties = d
        return record_end_user_invoice_payment_body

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
