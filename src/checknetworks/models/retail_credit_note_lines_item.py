from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RetailCreditNoteLinesItem")



@_attrs_define
class RetailCreditNoteLinesItem:
    """ 
        Attributes:
            description (str | Unset):
            quantity (float | str | Unset):
            amount_ex_gst (str | Unset):
            amount_gst (str | Unset):
            amount_inc_gst (str | Unset):
     """

    description: str | Unset = UNSET
    quantity: float | str | Unset = UNSET
    amount_ex_gst: str | Unset = UNSET
    amount_gst: str | Unset = UNSET
    amount_inc_gst: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        description = self.description

        quantity: float | str | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if description is not UNSET:
            field_dict["description"] = description
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if amount_ex_gst is not UNSET:
            field_dict["amountExGst"] = amount_ex_gst
        if amount_gst is not UNSET:
            field_dict["amountGst"] = amount_gst
        if amount_inc_gst is not UNSET:
            field_dict["amountIncGst"] = amount_inc_gst

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        def _parse_quantity(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        amount_ex_gst = d.pop("amountExGst", UNSET)

        amount_gst = d.pop("amountGst", UNSET)

        amount_inc_gst = d.pop("amountIncGst", UNSET)

        retail_credit_note_lines_item = cls(
            description=description,
            quantity=quantity,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
        )


        retail_credit_note_lines_item.additional_properties = d
        return retail_credit_note_lines_item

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
