from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListRetailUnpricedResponse200ResultsItemProposedPriceType0")



@_attrs_define
class ListRetailUnpricedResponse200ResultsItemProposedPriceType0:
    """ The default markup's price, which becomes the product's price when you accept it. It gives the price ex-GST and its
    GST under the product's GST treatment. A GST-free product has no GST. It is null when nothing prices the product.

        Attributes:
            price_ex_gst (str | Unset):  Example: 63.70.
            price_gst (str | Unset):  Example: 6.37.
            price_inc_gst (str | Unset):  Example: 70.07.
     """

    price_ex_gst: str | Unset = UNSET
    price_gst: str | Unset = UNSET
    price_inc_gst: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if price_ex_gst is not UNSET:
            field_dict["priceExGst"] = price_ex_gst
        if price_gst is not UNSET:
            field_dict["priceGst"] = price_gst
        if price_inc_gst is not UNSET:
            field_dict["priceIncGst"] = price_inc_gst

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price_ex_gst = d.pop("priceExGst", UNSET)

        price_gst = d.pop("priceGst", UNSET)

        price_inc_gst = d.pop("priceIncGst", UNSET)

        list_retail_unpriced_response_200_results_item_proposed_price_type_0 = cls(
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
        )


        list_retail_unpriced_response_200_results_item_proposed_price_type_0.additional_properties = d
        return list_retail_unpriced_response_200_results_item_proposed_price_type_0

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
