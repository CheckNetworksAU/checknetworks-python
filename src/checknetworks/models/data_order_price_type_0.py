from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DataOrderPriceType0")



@_attrs_define
class DataOrderPriceType0:
    """ The monthly charge and the one-off charges the order will start. It adds the plan and each add-on times its
    quantity, at your prices. Null for a key without `billing:read`, or where the plan is not priced for you.

        Attributes:
            currency (str):  Example: AUD.
            monthly_ex_gst (str):  Example: 79.00.
            monthly_gst (str):  Example: 7.90.
            monthly_inc_gst (str):  Example: 86.90.
            one_off_ex_gst (str):  Example: 0.00.
            one_off_gst (str):  Example: 0.00.
            one_off_inc_gst (str):  Example: 0.00.
     """

    currency: str
    monthly_ex_gst: str
    monthly_gst: str
    monthly_inc_gst: str
    one_off_ex_gst: str
    one_off_gst: str
    one_off_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        monthly_ex_gst = self.monthly_ex_gst

        monthly_gst = self.monthly_gst

        monthly_inc_gst = self.monthly_inc_gst

        one_off_ex_gst = self.one_off_ex_gst

        one_off_gst = self.one_off_gst

        one_off_inc_gst = self.one_off_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currency": currency,
            "monthlyExGst": monthly_ex_gst,
            "monthlyGst": monthly_gst,
            "monthlyIncGst": monthly_inc_gst,
            "oneOffExGst": one_off_ex_gst,
            "oneOffGst": one_off_gst,
            "oneOffIncGst": one_off_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        monthly_ex_gst = d.pop("monthlyExGst")

        monthly_gst = d.pop("monthlyGst")

        monthly_inc_gst = d.pop("monthlyIncGst")

        one_off_ex_gst = d.pop("oneOffExGst")

        one_off_gst = d.pop("oneOffGst")

        one_off_inc_gst = d.pop("oneOffIncGst")

        data_order_price_type_0 = cls(
            currency=currency,
            monthly_ex_gst=monthly_ex_gst,
            monthly_gst=monthly_gst,
            monthly_inc_gst=monthly_inc_gst,
            one_off_ex_gst=one_off_ex_gst,
            one_off_gst=one_off_gst,
            one_off_inc_gst=one_off_inc_gst,
        )


        data_order_price_type_0.additional_properties = d
        return data_order_price_type_0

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
