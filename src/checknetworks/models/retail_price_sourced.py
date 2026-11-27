from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.retail_price_sourced_source import check_retail_price_sourced_source
from ..models.retail_price_sourced_source import RetailPriceSourcedSource
from typing import cast






T = TypeVar("T", bound="RetailPriceSourced")



@_attrs_define
class RetailPriceSourced:
    """ The price that will bill today, ex-GST with its GST, and where it comes
    from. `service_price` is this service's own price. `retail_book` is your
    price book. `default_markup` is your markup on what we charge you.
    `unpriced` means nothing prices it. It bills nothing and holds the end
    user's invoice for you to approve.

        Attributes:
            source (RetailPriceSourcedSource):
            price_ex_gst (str):  Example: 45.00.
            price_gst (str):  Example: 4.50.
            price_inc_gst (str):  Example: 49.50.
     """

    source: RetailPriceSourcedSource
    price_ex_gst: str
    price_gst: str
    price_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        source: str = self.source

        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "source": source,
            "priceExGst": price_ex_gst,
            "priceGst": price_gst,
            "priceIncGst": price_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = check_retail_price_sourced_source(d.pop("source"))




        price_ex_gst = d.pop("priceExGst")

        price_gst = d.pop("priceGst")

        price_inc_gst = d.pop("priceIncGst")

        retail_price_sourced = cls(
            source=source,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
        )


        retail_price_sourced.additional_properties = d
        return retail_price_sourced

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
