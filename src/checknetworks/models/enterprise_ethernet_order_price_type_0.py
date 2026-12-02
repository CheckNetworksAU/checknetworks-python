from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.enterprise_ethernet_order_price_type_0_currency import check_enterprise_ethernet_order_price_type_0_currency
from ..models.enterprise_ethernet_order_price_type_0_currency import EnterpriseEthernetOrderPriceType0Currency
from typing import cast






T = TypeVar("T", bound="EnterpriseEthernetOrderPriceType0")



@_attrs_define
class EnterpriseEthernetOrderPriceType0:
    """ The monthly price the order was placed at, ex GST.

        Attributes:
            currency (EnterpriseEthernetOrderPriceType0Currency):
            monthly_ex_gst (str):  Example: 1250.00.
     """

    currency: EnterpriseEthernetOrderPriceType0Currency
    monthly_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        currency: str = self.currency

        monthly_ex_gst = self.monthly_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currency": currency,
            "monthlyExGst": monthly_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = check_enterprise_ethernet_order_price_type_0_currency(d.pop("currency"))




        monthly_ex_gst = d.pop("monthlyExGst")

        enterprise_ethernet_order_price_type_0 = cls(
            currency=currency,
            monthly_ex_gst=monthly_ex_gst,
        )


        enterprise_ethernet_order_price_type_0.additional_properties = d
        return enterprise_ethernet_order_price_type_0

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
