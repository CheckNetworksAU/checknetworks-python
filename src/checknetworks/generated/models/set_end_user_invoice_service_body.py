from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetEndUserInvoiceServiceBody")



@_attrs_define
class SetEndUserInvoiceServiceBody:
    """ 
        Attributes:
            invoice_label (None | str | Unset):
            po_number (None | str | Unset):
            cost_centre (None | str | Unset):
     """

    invoice_label: None | str | Unset = UNSET
    po_number: None | str | Unset = UNSET
    cost_centre: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        invoice_label: None | str | Unset
        if isinstance(self.invoice_label, Unset):
            invoice_label = UNSET
        else:
            invoice_label = self.invoice_label

        po_number: None | str | Unset
        if isinstance(self.po_number, Unset):
            po_number = UNSET
        else:
            po_number = self.po_number

        cost_centre: None | str | Unset
        if isinstance(self.cost_centre, Unset):
            cost_centre = UNSET
        else:
            cost_centre = self.cost_centre


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if invoice_label is not UNSET:
            field_dict["invoiceLabel"] = invoice_label
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if cost_centre is not UNSET:
            field_dict["costCentre"] = cost_centre

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_invoice_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_label = _parse_invoice_label(d.pop("invoiceLabel", UNSET))


        def _parse_po_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        po_number = _parse_po_number(d.pop("poNumber", UNSET))


        def _parse_cost_centre(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_centre = _parse_cost_centre(d.pop("costCentre", UNSET))


        set_end_user_invoice_service_body = cls(
            invoice_label=invoice_label,
            po_number=po_number,
            cost_centre=cost_centre,
        )


        set_end_user_invoice_service_body.additional_properties = d
        return set_end_user_invoice_service_body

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
