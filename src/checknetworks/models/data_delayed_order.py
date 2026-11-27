from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_delayed_order_order_type import check_data_delayed_order_order_type
from ..models.data_delayed_order_order_type import DataDelayedOrderOrderType
from ..models.data_delayed_order_state import check_data_delayed_order_state
from ..models.data_delayed_order_state import DataDelayedOrderState
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DataDelayedOrder")



@_attrs_define
class DataDelayedOrder:
    """ A held (Delayed) order in full. It has the fields you sent when you created it, plus the scheduled submission time.
    We hold the order ourselves. Nothing has gone to any carrier. That is why the reference is a Check Networks pending
    reference and not a carrier order id.

        Attributes:
            id (str | Unset): The Check Networks Delayed Order Reference #. Example: PND000000000000.
            carrier (str | Unset): The network the order will be placed on when it submits. Example: opticomm.
            order_type (DataDelayedOrderOrderType | Unset):
            state (DataDelayedOrderState | Unset): Always Delayed while the order is held.
            order_reference (str | Unset): The reference you sent when you created the order. Example: PO-2026-04821.
            sales_reference (None | str | Unset): The same value as `orderReference`, the order's sales reference. Example:
                PO-2026-04821.
            property_id (str | Unset): The network's reference for the property the order is for. It is an Opticomm Property
                ID (OPC #) or an nbn Location ID (LOC #). Example: OPC000000016441.
            bandwidth_product_sku (None | str | Unset): The Bandwidth Product SKU ordered. Example: Opt-WSL3-500-50.
            order_date (datetime.datetime | Unset): When the order was created.
            submit_date_time (datetime.datetime | None | Unset): When the order is scheduled to submit. Null while it is
                held for you. That means it was not sent at its time and needs you. Submit it now, give it a new time, or cancel
                it.
     """

    id: str | Unset = UNSET
    carrier: str | Unset = UNSET
    order_type: DataDelayedOrderOrderType | Unset = UNSET
    state: DataDelayedOrderState | Unset = UNSET
    order_reference: str | Unset = UNSET
    sales_reference: None | str | Unset = UNSET
    property_id: str | Unset = UNSET
    bandwidth_product_sku: None | str | Unset = UNSET
    order_date: datetime.datetime | Unset = UNSET
    submit_date_time: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        carrier = self.carrier

        order_type: str | Unset = UNSET
        if not isinstance(self.order_type, Unset):
            order_type = self.order_type


        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        order_reference = self.order_reference

        sales_reference: None | str | Unset
        if isinstance(self.sales_reference, Unset):
            sales_reference = UNSET
        else:
            sales_reference = self.sales_reference

        property_id = self.property_id

        bandwidth_product_sku: None | str | Unset
        if isinstance(self.bandwidth_product_sku, Unset):
            bandwidth_product_sku = UNSET
        else:
            bandwidth_product_sku = self.bandwidth_product_sku

        order_date: str | Unset = UNSET
        if not isinstance(self.order_date, Unset):
            order_date = self.order_date.isoformat()

        submit_date_time: None | str | Unset
        if isinstance(self.submit_date_time, Unset):
            submit_date_time = UNSET
        elif isinstance(self.submit_date_time, datetime.datetime):
            submit_date_time = self.submit_date_time.isoformat()
        else:
            submit_date_time = self.submit_date_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if order_type is not UNSET:
            field_dict["orderType"] = order_type
        if state is not UNSET:
            field_dict["state"] = state
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if sales_reference is not UNSET:
            field_dict["salesReference"] = sales_reference
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if bandwidth_product_sku is not UNSET:
            field_dict["bandwidthProductSku"] = bandwidth_product_sku
        if order_date is not UNSET:
            field_dict["orderDate"] = order_date
        if submit_date_time is not UNSET:
            field_dict["submitDateTime"] = submit_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        carrier = d.pop("carrier", UNSET)

        _order_type = d.pop("orderType", UNSET)
        order_type: DataDelayedOrderOrderType | Unset
        if isinstance(_order_type,  Unset):
            order_type = UNSET
        else:
            order_type = check_data_delayed_order_order_type(_order_type)




        _state = d.pop("state", UNSET)
        state: DataDelayedOrderState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_data_delayed_order_state(_state)




        order_reference = d.pop("orderReference", UNSET)

        def _parse_sales_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_reference = _parse_sales_reference(d.pop("salesReference", UNSET))


        property_id = d.pop("propertyId", UNSET)

        def _parse_bandwidth_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bandwidth_product_sku = _parse_bandwidth_product_sku(d.pop("bandwidthProductSku", UNSET))


        _order_date = d.pop("orderDate", UNSET)
        order_date: datetime.datetime | Unset
        if isinstance(_order_date,  Unset):
            order_date = UNSET
        else:
            order_date = datetime.datetime.fromisoformat(_order_date)




        def _parse_submit_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submit_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return submit_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        submit_date_time = _parse_submit_date_time(d.pop("submitDateTime", UNSET))


        data_delayed_order = cls(
            id=id,
            carrier=carrier,
            order_type=order_type,
            state=state,
            order_reference=order_reference,
            sales_reference=sales_reference,
            property_id=property_id,
            bandwidth_product_sku=bandwidth_product_sku,
            order_date=order_date,
            submit_date_time=submit_date_time,
        )


        data_delayed_order.additional_properties = d
        return data_delayed_order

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
