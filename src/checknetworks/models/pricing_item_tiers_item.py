from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PricingItemTiersItem")



@_attrs_define
class PricingItemTiersItem:
    """ 
        Attributes:
            from_ (int | Unset): The first quantity this tier's price applies to.
            to (int | None | Unset): The last quantity, or null for the top tier.
            price_ex_gst (str | Unset):
            price_gst (str | Unset):
            price_inc_gst (str | Unset):
     """

    from_: int | Unset = UNSET
    to: int | None | Unset = UNSET
    price_ex_gst: str | Unset = UNSET
    price_gst: str | Unset = UNSET
    price_inc_gst: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to: int | None | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        else:
            to = self.to

        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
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
        from_ = d.pop("from", UNSET)

        def _parse_to(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        to = _parse_to(d.pop("to", UNSET))


        price_ex_gst = d.pop("priceExGst", UNSET)

        price_gst = d.pop("priceGst", UNSET)

        price_inc_gst = d.pop("priceIncGst", UNSET)

        pricing_item_tiers_item = cls(
            from_=from_,
            to=to,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
        )


        pricing_item_tiers_item.additional_properties = d
        return pricing_item_tiers_item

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
