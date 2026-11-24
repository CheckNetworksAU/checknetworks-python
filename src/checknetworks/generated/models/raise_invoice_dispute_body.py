from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="RaiseInvoiceDisputeBody")



@_attrs_define
class RaiseInvoiceDisputeBody:
    """ 
        Attributes:
            reason (str):
            amount (str): The amount disputed, with GST, up to two decimals. Example: 45.00.
            line_id (UUID | Unset): The line disputed, by its `id` (a uuid) from the invoice's `lineItems`. Leave it out for
                the invoice as a whole.
     """

    reason: str
    amount: str
    line_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        amount = self.amount

        line_id: str | Unset = UNSET
        if not isinstance(self.line_id, Unset):
            line_id = str(self.line_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "amount": amount,
        })
        if line_id is not UNSET:
            field_dict["lineId"] = line_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        amount = d.pop("amount")

        _line_id = d.pop("lineId", UNSET)
        line_id: UUID | Unset
        if isinstance(_line_id,  Unset):
            line_id = UNSET
        else:
            line_id = UUID(_line_id)




        raise_invoice_dispute_body = cls(
            reason=reason,
            amount=amount,
            line_id=line_id,
        )


        raise_invoice_dispute_body.additional_properties = d
        return raise_invoice_dispute_body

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
