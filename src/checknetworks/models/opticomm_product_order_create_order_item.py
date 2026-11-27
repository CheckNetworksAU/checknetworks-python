from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.opticomm_product_order_create_order_item_action import check_opticomm_product_order_create_order_item_action
from ..models.opticomm_product_order_create_order_item_action import OpticommProductOrderCreateOrderItemAction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_order_product import OpticommOrderProduct





T = TypeVar("T", bound="OpticommProductOrderCreateOrderItem")



@_attrs_define
class OpticommProductOrderCreateOrderItem:
    """ The order line item. A Connect carries the end-user facts; a Modify or Disconnect names the Product Instance (OPI #)
    in `product.id`.

        Attributes:
            action (OpticommProductOrderCreateOrderItemAction | Unset):
            product (OpticommOrderProduct | Unset): A product / resource / service record inside an Opticomm order — the
                carrier's own record shape, minus Check Networks' upstream account and interconnect identifiers.
     """

    action: OpticommProductOrderCreateOrderItemAction | Unset = UNSET
    product: OpticommOrderProduct | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_order_product import OpticommOrderProduct # noqa: PLC0415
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
        if action is not UNSET:
            field_dict["action"] = action
        if product is not UNSET:
            field_dict["product"] = product

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_order_product import OpticommOrderProduct # noqa: PLC0415
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: OpticommProductOrderCreateOrderItemAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_opticomm_product_order_create_order_item_action(_action)




        _product = d.pop("product", UNSET)
        product: OpticommOrderProduct | Unset
        if isinstance(_product,  Unset):
            product = UNSET
        else:
            product = OpticommOrderProduct.from_dict(_product)




        opticomm_product_order_create_order_item = cls(
            action=action,
            product=product,
        )


        opticomm_product_order_create_order_item.additional_properties = d
        return opticomm_product_order_create_order_item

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
