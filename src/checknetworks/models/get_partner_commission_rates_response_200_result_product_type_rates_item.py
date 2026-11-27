from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem")



@_attrs_define
class GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem:
    """ 
        Attributes:
            product_type (str | Unset):
            rate_percent (str | Unset):
     """

    product_type: str | Unset = UNSET
    rate_percent: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_type = self.product_type

        rate_percent = self.rate_percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if rate_percent is not UNSET:
            field_dict["ratePercent"] = rate_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_type = d.pop("productType", UNSET)

        rate_percent = d.pop("ratePercent", UNSET)

        get_partner_commission_rates_response_200_result_product_type_rates_item = cls(
            product_type=product_type,
            rate_percent=rate_percent,
        )


        get_partner_commission_rates_response_200_result_product_type_rates_item.additional_properties = d
        return get_partner_commission_rates_response_200_result_product_type_rates_item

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
