from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="RetailInvoiceLinesItem")



@_attrs_define
class RetailInvoiceLinesItem:
    """ 
        Attributes:
            id (UUID | Unset): The line's public id, for a dispute's `invoiceLineId`.
            description (str | Unset):
            service_type (None | str | Unset):
            quantity (float | str | Unset):
            unit_price_ex_gst (str | Unset): Up to 5 decimals. Example: 45.41.
            amount_ex_gst (str | Unset):
            amount_gst (str | Unset):
            amount_inc_gst (str | Unset):
            service_period_start (datetime.date | None | Unset):
            service_period_end (datetime.date | None | Unset):
     """

    id: UUID | Unset = UNSET
    description: str | Unset = UNSET
    service_type: None | str | Unset = UNSET
    quantity: float | str | Unset = UNSET
    unit_price_ex_gst: str | Unset = UNSET
    amount_ex_gst: str | Unset = UNSET
    amount_gst: str | Unset = UNSET
    amount_inc_gst: str | Unset = UNSET
    service_period_start: datetime.date | None | Unset = UNSET
    service_period_end: datetime.date | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        description = self.description

        service_type: None | str | Unset
        if isinstance(self.service_type, Unset):
            service_type = UNSET
        else:
            service_type = self.service_type

        quantity: float | str | Unset
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        unit_price_ex_gst = self.unit_price_ex_gst

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst

        service_period_start: None | str | Unset
        if isinstance(self.service_period_start, Unset):
            service_period_start = UNSET
        elif isinstance(self.service_period_start, datetime.date):
            service_period_start = self.service_period_start.isoformat()
        else:
            service_period_start = self.service_period_start

        service_period_end: None | str | Unset
        if isinstance(self.service_period_end, Unset):
            service_period_end = UNSET
        elif isinstance(self.service_period_end, datetime.date):
            service_period_end = self.service_period_end.isoformat()
        else:
            service_period_end = self.service_period_end


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if service_type is not UNSET:
            field_dict["serviceType"] = service_type
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit_price_ex_gst is not UNSET:
            field_dict["unitPriceExGst"] = unit_price_ex_gst
        if amount_ex_gst is not UNSET:
            field_dict["amountExGst"] = amount_ex_gst
        if amount_gst is not UNSET:
            field_dict["amountGst"] = amount_gst
        if amount_inc_gst is not UNSET:
            field_dict["amountIncGst"] = amount_inc_gst
        if service_period_start is not UNSET:
            field_dict["servicePeriodStart"] = service_period_start
        if service_period_end is not UNSET:
            field_dict["servicePeriodEnd"] = service_period_end

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        description = d.pop("description", UNSET)

        def _parse_service_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_type = _parse_service_type(d.pop("serviceType", UNSET))


        def _parse_quantity(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        unit_price_ex_gst = d.pop("unitPriceExGst", UNSET)

        amount_ex_gst = d.pop("amountExGst", UNSET)

        amount_gst = d.pop("amountGst", UNSET)

        amount_inc_gst = d.pop("amountIncGst", UNSET)

        def _parse_service_period_start(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_period_start_type_0 = datetime.date.fromisoformat(data)



                return service_period_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        service_period_start = _parse_service_period_start(d.pop("servicePeriodStart", UNSET))


        def _parse_service_period_end(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_period_end_type_0 = datetime.date.fromisoformat(data)



                return service_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        service_period_end = _parse_service_period_end(d.pop("servicePeriodEnd", UNSET))


        retail_invoice_lines_item = cls(
            id=id,
            description=description,
            service_type=service_type,
            quantity=quantity,
            unit_price_ex_gst=unit_price_ex_gst,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
            service_period_start=service_period_start,
            service_period_end=service_period_end,
        )


        retail_invoice_lines_item.additional_properties = d
        return retail_invoice_lines_item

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
