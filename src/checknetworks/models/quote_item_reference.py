from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quote_item_reference_action import check_quote_item_reference_action
from ..models.quote_item_reference_action import QuoteItemReferenceAction
from ..models.quote_item_reference_status import check_quote_item_reference_status
from ..models.quote_item_reference_status import QuoteItemReferenceStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.product_reference import ProductReference
  from ..models.quote_price import QuotePrice





T = TypeVar("T", bound="QuoteItemReference")



@_attrs_define
class QuoteItemReference:
    """ 
        Attributes:
            action (QuoteItemReferenceAction | Unset):  Example: ADD.
            status (QuoteItemReferenceStatus | Unset): Status of the Quote Item Example: Acknowledged.
            quote_price (list[QuotePrice] | Unset):
            product (ProductReference | Unset):
     """

    action: QuoteItemReferenceAction | Unset = UNSET
    status: QuoteItemReferenceStatus | Unset = UNSET
    quote_price: list[QuotePrice] | Unset = UNSET
    product: ProductReference | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.product_reference import ProductReference # noqa: PLC0415
        from ..models.quote_price import QuotePrice # noqa: PLC0415
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        quote_price: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quote_price, Unset):
            quote_price = []
            for quote_price_item_data in self.quote_price:
                quote_price_item = quote_price_item_data.to_dict()
                quote_price.append(quote_price_item)



        product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product, Unset):
            product = self.product.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if action is not UNSET:
            field_dict["action"] = action
        if status is not UNSET:
            field_dict["status"] = status
        if quote_price is not UNSET:
            field_dict["quotePrice"] = quote_price
        if product is not UNSET:
            field_dict["product"] = product

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_reference import ProductReference # noqa: PLC0415
        from ..models.quote_price import QuotePrice # noqa: PLC0415
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: QuoteItemReferenceAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = check_quote_item_reference_action(_action)




        _status = d.pop("status", UNSET)
        status: QuoteItemReferenceStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_quote_item_reference_status(_status)




        _quote_price = d.pop("quotePrice", UNSET)
        quote_price: list[QuotePrice] | Unset = UNSET
        if _quote_price is not UNSET:
            quote_price = []
            for quote_price_item_data in _quote_price:
                quote_price_item = QuotePrice.from_dict(quote_price_item_data)



                quote_price.append(quote_price_item)


        _product = d.pop("product", UNSET)
        product: ProductReference | Unset
        if isinstance(_product,  Unset):
            product = UNSET
        else:
            product = ProductReference.from_dict(_product)




        quote_item_reference = cls(
            action=action,
            status=status,
            quote_price=quote_price,
            product=product,
        )


        quote_item_reference.additional_properties = d
        return quote_item_reference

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
