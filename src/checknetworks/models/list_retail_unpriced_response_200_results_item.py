from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.list_retail_unpriced_response_200_results_item_proposed_price_type_0 import ListRetailUnpricedResponse200ResultsItemProposedPriceType0





T = TypeVar("T", bound="ListRetailUnpricedResponse200ResultsItem")



@_attrs_define
class ListRetailUnpricedResponse200ResultsItem:
    """ 
        Attributes:
            product_id (UUID): The product's public id. Example: 6f1c2a9e-4b7d-4e2a-9c1f-2d8b5e7a3c10.
            product (str):  Example: nbn 100/20 Home.
            sku (str):  Example: NBN-100-20.
            end_users (int): How many live services of your end users are on it. Example: 3.
            bills (bool): True when it bills at your default markup. False when it holds invoices.
            proposed_price (ListRetailUnpricedResponse200ResultsItemProposedPriceType0 | None): The default markup's price,
                which becomes the product's price when you accept it. It gives the price ex-GST and its GST under the product's
                GST treatment. A GST-free product has no GST. It is null when nothing prices the product.
            currency (str):  Example: AUD.
     """

    product_id: UUID
    product: str
    sku: str
    end_users: int
    bills: bool
    proposed_price: ListRetailUnpricedResponse200ResultsItemProposedPriceType0 | None
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_retail_unpriced_response_200_results_item_proposed_price_type_0 import ListRetailUnpricedResponse200ResultsItemProposedPriceType0 # noqa: PLC0415
        product_id = str(self.product_id)

        product = self.product

        sku = self.sku

        end_users = self.end_users

        bills = self.bills

        proposed_price: dict[str, Any] | None
        if isinstance(self.proposed_price, ListRetailUnpricedResponse200ResultsItemProposedPriceType0):
            proposed_price = self.proposed_price.to_dict()
        else:
            proposed_price = self.proposed_price

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "productId": product_id,
            "product": product,
            "sku": sku,
            "endUsers": end_users,
            "bills": bills,
            "proposedPrice": proposed_price,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_retail_unpriced_response_200_results_item_proposed_price_type_0 import ListRetailUnpricedResponse200ResultsItemProposedPriceType0 # noqa: PLC0415
        d = dict(src_dict)
        product_id = UUID(d.pop("productId"))




        product = d.pop("product")

        sku = d.pop("sku")

        end_users = d.pop("endUsers")

        bills = d.pop("bills")

        def _parse_proposed_price(data: object) -> ListRetailUnpricedResponse200ResultsItemProposedPriceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                proposed_price_type_0 = ListRetailUnpricedResponse200ResultsItemProposedPriceType0.from_dict(data)



                return proposed_price_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListRetailUnpricedResponse200ResultsItemProposedPriceType0 | None, data)

        proposed_price = _parse_proposed_price(d.pop("proposedPrice"))


        currency = d.pop("currency")

        list_retail_unpriced_response_200_results_item = cls(
            product_id=product_id,
            product=product,
            sku=sku,
            end_users=end_users,
            bills=bills,
            proposed_price=proposed_price,
            currency=currency,
        )


        list_retail_unpriced_response_200_results_item.additional_properties = d
        return list_retail_unpriced_response_200_results_item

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
