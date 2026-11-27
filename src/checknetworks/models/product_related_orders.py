from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.product_instance_reference import ProductInstanceReference
  from ..models.product_related_order import ProductRelatedOrder





T = TypeVar("T", bound="ProductRelatedOrders")



@_attrs_define
class ProductRelatedOrders:
    """ 
        Attributes:
            reference (str | Unset): The Product Instance or Product Service reference to query.
            query_date_time (datetime.datetime | Unset): The date and time this query was made
            product_instance (ProductInstanceReference | Unset):
            connect_order (ProductRelatedOrder | Unset):
            disconnect_orders (list[ProductRelatedOrder] | Unset):
            modify_orders (list[ProductRelatedOrder] | Unset):
     """

    reference: str | Unset = UNSET
    query_date_time: datetime.datetime | Unset = UNSET
    product_instance: ProductInstanceReference | Unset = UNSET
    connect_order: ProductRelatedOrder | Unset = UNSET
    disconnect_orders: list[ProductRelatedOrder] | Unset = UNSET
    modify_orders: list[ProductRelatedOrder] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_instance_reference import ProductInstanceReference # noqa: PLC0415
        from ..models.product_related_order import ProductRelatedOrder # noqa: PLC0415
        reference = self.reference

        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        product_instance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_instance, Unset):
            product_instance = self.product_instance.to_dict()

        connect_order: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connect_order, Unset):
            connect_order = self.connect_order.to_dict()

        disconnect_orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disconnect_orders, Unset):
            disconnect_orders = []
            for disconnect_orders_item_data in self.disconnect_orders:
                disconnect_orders_item = disconnect_orders_item_data.to_dict()
                disconnect_orders.append(disconnect_orders_item)



        modify_orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.modify_orders, Unset):
            modify_orders = []
            for modify_orders_item_data in self.modify_orders:
                modify_orders_item = modify_orders_item_data.to_dict()
                modify_orders.append(modify_orders_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if product_instance is not UNSET:
            field_dict["productInstance"] = product_instance
        if connect_order is not UNSET:
            field_dict["connectOrder"] = connect_order
        if disconnect_orders is not UNSET:
            field_dict["disconnectOrders"] = disconnect_orders
        if modify_orders is not UNSET:
            field_dict["modifyOrders"] = modify_orders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_instance_reference import ProductInstanceReference # noqa: PLC0415
        from ..models.product_related_order import ProductRelatedOrder # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        _product_instance = d.pop("productInstance", UNSET)
        product_instance: ProductInstanceReference | Unset
        if isinstance(_product_instance,  Unset):
            product_instance = UNSET
        else:
            product_instance = ProductInstanceReference.from_dict(_product_instance)




        _connect_order = d.pop("connectOrder", UNSET)
        connect_order: ProductRelatedOrder | Unset
        if isinstance(_connect_order,  Unset):
            connect_order = UNSET
        else:
            connect_order = ProductRelatedOrder.from_dict(_connect_order)




        _disconnect_orders = d.pop("disconnectOrders", UNSET)
        disconnect_orders: list[ProductRelatedOrder] | Unset = UNSET
        if _disconnect_orders is not UNSET:
            disconnect_orders = []
            for disconnect_orders_item_data in _disconnect_orders:
                disconnect_orders_item = ProductRelatedOrder.from_dict(disconnect_orders_item_data)



                disconnect_orders.append(disconnect_orders_item)


        _modify_orders = d.pop("modifyOrders", UNSET)
        modify_orders: list[ProductRelatedOrder] | Unset = UNSET
        if _modify_orders is not UNSET:
            modify_orders = []
            for modify_orders_item_data in _modify_orders:
                modify_orders_item = ProductRelatedOrder.from_dict(modify_orders_item_data)



                modify_orders.append(modify_orders_item)


        product_related_orders = cls(
            reference=reference,
            query_date_time=query_date_time,
            product_instance=product_instance,
            connect_order=connect_order,
            disconnect_orders=disconnect_orders,
            modify_orders=modify_orders,
        )


        product_related_orders.additional_properties = d
        return product_related_orders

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
