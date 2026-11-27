from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetPartnerCommissionRatesResponse200ResultProductRatesItem")



@_attrs_define
class GetPartnerCommissionRatesResponse200ResultProductRatesItem:
    """ 
        Attributes:
            product_sku (None | str | Unset):
            product_name (None | str | Unset):
            rate_percent (str | Unset):
     """

    product_sku: None | str | Unset = UNSET
    product_name: None | str | Unset = UNSET
    rate_percent: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        product_sku: None | str | Unset
        if isinstance(self.product_sku, Unset):
            product_sku = UNSET
        else:
            product_sku = self.product_sku

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        rate_percent = self.rate_percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if product_sku is not UNSET:
            field_dict["productSku"] = product_sku
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if rate_percent is not UNSET:
            field_dict["ratePercent"] = rate_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_product_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_sku = _parse_product_sku(d.pop("productSku", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        rate_percent = d.pop("ratePercent", UNSET)

        get_partner_commission_rates_response_200_result_product_rates_item = cls(
            product_sku=product_sku,
            product_name=product_name,
            rate_percent=rate_percent,
        )


        get_partner_commission_rates_response_200_result_product_rates_item.additional_properties = d
        return get_partner_commission_rates_response_200_result_product_rates_item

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
