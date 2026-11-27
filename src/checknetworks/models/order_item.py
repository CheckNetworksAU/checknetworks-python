from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.order_item_action import check_order_item_action
from ..models.order_item_action import OrderItemAction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.base_product_reference_or_value import BaseProductReferenceOrValue





T = TypeVar("T", bound="OrderItem")



@_attrs_define
class OrderItem:
    """ 
        Attributes:
            id (str | Unset): Identifier of the line item (generally it is a sequence number 01, 02, 03, ...). Default is
                "01"
            action (OrderItemAction | Unset): The action to be carried out on the Product. Example: ADD.
            product (BaseProductReferenceOrValue | Unset): A product, resource or service on an order. The identifier is
                always present; the remaining fields are those nbn returns for the kind of thing it is (a Product Instance, an
                NTD, a UNI-D port, or an AVC), so a given record carries the subset that applies to it.
     """

    id: str | Unset = UNSET
    action: OrderItemAction | Unset = UNSET
    product: BaseProductReferenceOrValue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.base_product_reference_or_value import BaseProductReferenceOrValue # noqa: PLC0415
        id = self.id

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product, Unset):
            product = self.product.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if action is not UNSET:
            field_dict["action"] = action
        if product is not UNSET:
            field_dict["product"] = product

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.base_product_reference_or_value import BaseProductReferenceOrValue # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _action = d.pop("action", UNSET)
        action: OrderItemAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_order_item_action(_action)




        _product = d.pop("product", UNSET)
        product: BaseProductReferenceOrValue | Unset
        if isinstance(_product,  Unset):
            product = UNSET
        else:
            product = BaseProductReferenceOrValue.from_dict(_product)




        order_item = cls(
            id=id,
            action=action,
            product=product,
        )


        order_item.additional_properties = d
        return order_item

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
