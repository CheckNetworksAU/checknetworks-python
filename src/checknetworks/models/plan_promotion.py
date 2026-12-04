from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="PlanPromotion")



@_attrs_define
class PlanPromotion:
    """ A promotion on the price, and the price you would pay with it.

        Attributes:
            name (str):  Example: Free connection in May.
            ends_on (datetime.date | None): The promotion's last day. Example: 2026-05-31.
            price_ex_gst (str): The price with the promotion, without GST. Example: 0.00.
            price_gst (str):  Example: 0.00.
            price_inc_gst (str):  Example: 0.00.
     """

    name: str
    ends_on: datetime.date | None
    price_ex_gst: str
    price_gst: str
    price_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        ends_on: None | str
        if isinstance(self.ends_on, datetime.date):
            ends_on = self.ends_on.isoformat()
        else:
            ends_on = self.ends_on

        price_ex_gst = self.price_ex_gst

        price_gst = self.price_gst

        price_inc_gst = self.price_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "endsOn": ends_on,
            "priceExGst": price_ex_gst,
            "priceGst": price_gst,
            "priceIncGst": price_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_ends_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_on_type_0 = datetime.date.fromisoformat(data)



                return ends_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        ends_on = _parse_ends_on(d.pop("endsOn"))


        price_ex_gst = d.pop("priceExGst")

        price_gst = d.pop("priceGst")

        price_inc_gst = d.pop("priceIncGst")

        plan_promotion = cls(
            name=name,
            ends_on=ends_on,
            price_ex_gst=price_ex_gst,
            price_gst=price_gst,
            price_inc_gst=price_inc_gst,
        )


        plan_promotion.additional_properties = d
        return plan_promotion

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
