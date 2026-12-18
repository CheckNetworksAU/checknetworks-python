from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostEndUserLedgerAdjustmentBody")



@_attrs_define
class PostEndUserLedgerAdjustmentBody:
    """ 
        Attributes:
            amount (str): Signed, inc. GST, as a dollar string. Not zero. Example: -12.50.
            reason (str):
            invoice (None | str | Unset): For a credit only: the id of the end user's invoice to credit. Without it, the
                credit goes against their oldest invoice with an amount still uncredited.
     """

    amount: str
    reason: str
    invoice: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        reason = self.reason

        invoice: None | str | Unset
        if isinstance(self.invoice, Unset):
            invoice = UNSET
        else:
            invoice = self.invoice


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "amount": amount,
            "reason": reason,
        })
        if invoice is not UNSET:
            field_dict["invoice"] = invoice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        reason = d.pop("reason")

        def _parse_invoice(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice = _parse_invoice(d.pop("invoice", UNSET))


        post_end_user_ledger_adjustment_body = cls(
            amount=amount,
            reason=reason,
            invoice=invoice,
        )


        post_end_user_ledger_adjustment_body.additional_properties = d
        return post_end_user_ledger_adjustment_body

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
