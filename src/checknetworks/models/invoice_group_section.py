from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="InvoiceGroupSection")



@_attrs_define
class InvoiceGroupSection:
    """ One section of an issued invoice. It holds an invoice group's lines and subtotal, as the group stood when we built
    the invoice. Lines in no group are the Other section, with a null `groupId`. Money is in dollars. The subtotal comes
    as ex GST, GST and inc GST.

        Attributes:
            group_id (None | UUID): The group's public id. Null for Other. Example: 8d3f1a62-4c9e-4b07-a2d5-6e1b9c7f3a48.
            name (str):  Example: Brisbane office.
            line_ids (list[UUID]): The public ids of the section's lines, as `lineItems[].id`. Example:
                ['2f7c9b14-8a3e-4d61-b5f2-0c9e4a7d1b36'].
            subtotal_ex_gst (str):  Example: 120.00.
            subtotal_gst (str):  Example: 12.00.
            subtotal_inc_gst (str):  Example: 132.00.
            currency (str):  Example: AUD.
            description (None | str | Unset):  Example: Level 3, 100 Eagle St.
            po_number (None | str | Unset):  Example: PO-4471.
            cost_centre (None | str | Unset):  Example: CC-210.
     """

    group_id: None | UUID
    name: str
    line_ids: list[UUID]
    subtotal_ex_gst: str
    subtotal_gst: str
    subtotal_inc_gst: str
    currency: str
    description: None | str | Unset = UNSET
    po_number: None | str | Unset = UNSET
    cost_centre: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        group_id: None | str
        if isinstance(self.group_id, UUID):
            group_id = str(self.group_id)
        else:
            group_id = self.group_id

        name = self.name

        line_ids = []
        for line_ids_item_data in self.line_ids:
            line_ids_item = str(line_ids_item_data)
            line_ids.append(line_ids_item)



        subtotal_ex_gst = self.subtotal_ex_gst

        subtotal_gst = self.subtotal_gst

        subtotal_inc_gst = self.subtotal_inc_gst

        currency = self.currency

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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
            "groupId": group_id,
            "name": name,
            "lineIds": line_ids,
            "subtotalExGst": subtotal_ex_gst,
            "subtotalGst": subtotal_gst,
            "subtotalIncGst": subtotal_inc_gst,
            "currency": currency,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if cost_centre is not UNSET:
            field_dict["costCentre"] = cost_centre

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_group_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                group_id_type_0 = UUID(data)



                return group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        group_id = _parse_group_id(d.pop("groupId"))


        name = d.pop("name")

        line_ids = []
        _line_ids = d.pop("lineIds")
        for line_ids_item_data in (_line_ids):
            line_ids_item = UUID(line_ids_item_data)



            line_ids.append(line_ids_item)


        subtotal_ex_gst = d.pop("subtotalExGst")

        subtotal_gst = d.pop("subtotalGst")

        subtotal_inc_gst = d.pop("subtotalIncGst")

        currency = d.pop("currency")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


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


        invoice_group_section = cls(
            group_id=group_id,
            name=name,
            line_ids=line_ids,
            subtotal_ex_gst=subtotal_ex_gst,
            subtotal_gst=subtotal_gst,
            subtotal_inc_gst=subtotal_inc_gst,
            currency=currency,
            description=description,
            po_number=po_number,
            cost_centre=cost_centre,
        )


        invoice_group_section.additional_properties = d
        return invoice_group_section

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
