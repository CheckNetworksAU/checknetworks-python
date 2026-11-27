from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetCreditNoteResponse200ResultLineItemsItem")



@_attrs_define
class GetCreditNoteResponse200ResultLineItemsItem:
    """ 
        Attributes:
            description (str | Unset):  Example: Rating correction — Mobile calls, January 2024.
            quantity (int | None | Unset):
            total (str | Unset): The line credit with GST. Deprecated, so read `totalIncGst`. Example: 12.50.
            tax (str | Unset): The GST. Deprecated, so read `totalGst`. Example: 1.14.
            total_ex_gst (str | Unset):  Example: 11.36.
            total_gst (str | Unset):  Example: 1.14.
            total_inc_gst (str | Unset):  Example: 12.50.
            currency (str | Unset): The currency of the line amounts. Example: AUD.
     """

    description: str | Unset = UNSET
    quantity: int | None | Unset = UNSET
    total: str | Unset = UNSET
    tax: str | Unset = UNSET
    total_ex_gst: str | Unset = UNSET
    total_gst: str | Unset = UNSET
    total_inc_gst: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        description = self.description

        quantity: int | None | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        total = self.total

        tax = self.tax

        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if description is not UNSET:
            field_dict["description"] = description
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if total is not UNSET:
            field_dict["total"] = total
        if tax is not UNSET:
            field_dict["tax"] = tax
        if total_ex_gst is not UNSET:
            field_dict["totalExGst"] = total_ex_gst
        if total_gst is not UNSET:
            field_dict["totalGst"] = total_gst
        if total_inc_gst is not UNSET:
            field_dict["totalIncGst"] = total_inc_gst
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        def _parse_quantity(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        total = d.pop("total", UNSET)

        tax = d.pop("tax", UNSET)

        total_ex_gst = d.pop("totalExGst", UNSET)

        total_gst = d.pop("totalGst", UNSET)

        total_inc_gst = d.pop("totalIncGst", UNSET)

        currency = d.pop("currency", UNSET)

        get_credit_note_response_200_result_line_items_item = cls(
            description=description,
            quantity=quantity,
            total=total,
            tax=tax,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            currency=currency,
        )


        get_credit_note_response_200_result_line_items_item.additional_properties = d
        return get_credit_note_response_200_result_line_items_item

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
