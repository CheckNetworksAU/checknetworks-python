from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="DataOrderCreateAddonsType0Item")



@_attrs_define
class DataOrderCreateAddonsType0Item:
    """ 
        Attributes:
            product_id (UUID): The add-on product's public id, as an order's `addons` show it in `GET
                /data/orders/{orderId}`. Example: 6f1c2a9e-4b7d-4e2a-9c1f-2d8b5e7a3c10.
            quantity (int | Unset):  Default: 1.
     """

    product_id: UUID
    quantity: int | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_id = str(self.product_id)

        quantity = self.quantity


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "productId": product_id,
        })
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_id = UUID(d.pop("productId"))




        quantity = d.pop("quantity", UNSET)

        data_order_create_addons_type_0_item = cls(
            product_id=product_id,
            quantity=quantity,
        )


        data_order_create_addons_type_0_item.additional_properties = d
        return data_order_create_addons_type_0_item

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
