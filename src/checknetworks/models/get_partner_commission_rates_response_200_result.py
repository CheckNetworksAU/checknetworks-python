from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_partner_commission_rates_response_200_result_product_rates_item import GetPartnerCommissionRatesResponse200ResultProductRatesItem
  from ..models.get_partner_commission_rates_response_200_result_product_type_rates_item import GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem





T = TypeVar("T", bound="GetPartnerCommissionRatesResponse200Result")



@_attrs_define
class GetPartnerCommissionRatesResponse200Result:
    """ 
        Attributes:
            partner_id (str | Unset):
            partner_name (str | Unset):
            basis (str | Unset):
            default_rate_percent (None | str | Unset):  Example: 12.5.
            product_type_rates (list[GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem] | Unset):
            product_rates (list[GetPartnerCommissionRatesResponse200ResultProductRatesItem] | Unset):
     """

    partner_id: str | Unset = UNSET
    partner_name: str | Unset = UNSET
    basis: str | Unset = UNSET
    default_rate_percent: None | str | Unset = UNSET
    product_type_rates: list[GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem] | Unset = UNSET
    product_rates: list[GetPartnerCommissionRatesResponse200ResultProductRatesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_partner_commission_rates_response_200_result_product_rates_item import GetPartnerCommissionRatesResponse200ResultProductRatesItem # noqa: PLC0415
        from ..models.get_partner_commission_rates_response_200_result_product_type_rates_item import GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem # noqa: PLC0415
        partner_id = self.partner_id

        partner_name = self.partner_name

        basis = self.basis

        default_rate_percent: None | str | Unset
        if isinstance(self.default_rate_percent, Unset):
            default_rate_percent = UNSET
        else:
            default_rate_percent = self.default_rate_percent

        product_type_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_type_rates, Unset):
            product_type_rates = []
            for product_type_rates_item_data in self.product_type_rates:
                product_type_rates_item = product_type_rates_item_data.to_dict()
                product_type_rates.append(product_type_rates_item)



        product_rates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.product_rates, Unset):
            product_rates = []
            for product_rates_item_data in self.product_rates:
                product_rates_item = product_rates_item_data.to_dict()
                product_rates.append(product_rates_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if basis is not UNSET:
            field_dict["basis"] = basis
        if default_rate_percent is not UNSET:
            field_dict["defaultRatePercent"] = default_rate_percent
        if product_type_rates is not UNSET:
            field_dict["productTypeRates"] = product_type_rates
        if product_rates is not UNSET:
            field_dict["productRates"] = product_rates

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_partner_commission_rates_response_200_result_product_rates_item import GetPartnerCommissionRatesResponse200ResultProductRatesItem # noqa: PLC0415
        from ..models.get_partner_commission_rates_response_200_result_product_type_rates_item import GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem # noqa: PLC0415
        d = dict(src_dict)
        partner_id = d.pop("partnerId", UNSET)

        partner_name = d.pop("partnerName", UNSET)

        basis = d.pop("basis", UNSET)

        def _parse_default_rate_percent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_rate_percent = _parse_default_rate_percent(d.pop("defaultRatePercent", UNSET))


        _product_type_rates = d.pop("productTypeRates", UNSET)
        product_type_rates: list[GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem] | Unset = UNSET
        if _product_type_rates is not UNSET:
            product_type_rates = []
            for product_type_rates_item_data in _product_type_rates:
                product_type_rates_item = GetPartnerCommissionRatesResponse200ResultProductTypeRatesItem.from_dict(product_type_rates_item_data)



                product_type_rates.append(product_type_rates_item)


        _product_rates = d.pop("productRates", UNSET)
        product_rates: list[GetPartnerCommissionRatesResponse200ResultProductRatesItem] | Unset = UNSET
        if _product_rates is not UNSET:
            product_rates = []
            for product_rates_item_data in _product_rates:
                product_rates_item = GetPartnerCommissionRatesResponse200ResultProductRatesItem.from_dict(product_rates_item_data)



                product_rates.append(product_rates_item)


        get_partner_commission_rates_response_200_result = cls(
            partner_id=partner_id,
            partner_name=partner_name,
            basis=basis,
            default_rate_percent=default_rate_percent,
            product_type_rates=product_type_rates,
            product_rates=product_rates,
        )


        get_partner_commission_rates_response_200_result.additional_properties = d
        return get_partner_commission_rates_response_200_result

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
