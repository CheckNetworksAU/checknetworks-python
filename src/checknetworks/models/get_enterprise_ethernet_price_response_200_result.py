from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_enterprise_ethernet_price_response_200_result_bandwidth import check_get_enterprise_ethernet_price_response_200_result_bandwidth
from ..models.get_enterprise_ethernet_price_response_200_result_bandwidth import GetEnterpriseEthernetPriceResponse200ResultBandwidth
from ..models.get_enterprise_ethernet_price_response_200_result_class_of_service import check_get_enterprise_ethernet_price_response_200_result_class_of_service
from ..models.get_enterprise_ethernet_price_response_200_result_class_of_service import GetEnterpriseEthernetPriceResponse200ResultClassOfService
from ..models.get_enterprise_ethernet_price_response_200_result_currency import check_get_enterprise_ethernet_price_response_200_result_currency
from ..models.get_enterprise_ethernet_price_response_200_result_currency import GetEnterpriseEthernetPriceResponse200ResultCurrency
from ..models.get_enterprise_ethernet_price_response_200_result_term import check_get_enterprise_ethernet_price_response_200_result_term
from ..models.get_enterprise_ethernet_price_response_200_result_term import GetEnterpriseEthernetPriceResponse200ResultTerm
from typing import cast






T = TypeVar("T", bound="GetEnterpriseEthernetPriceResponse200Result")



@_attrs_define
class GetEnterpriseEthernetPriceResponse200Result:
    """ 
        Attributes:
            quote_id (str):
            class_of_service (GetEnterpriseEthernetPriceResponse200ResultClassOfService):
            bandwidth (GetEnterpriseEthernetPriceResponse200ResultBandwidth):
            term (GetEnterpriseEthernetPriceResponse200ResultTerm):
            product_sku (str):  Example: NBN_EE_LOW_R1_R3_500_36M_CBD.
            product_name (str):
            currency (GetEnterpriseEthernetPriceResponse200ResultCurrency):
            monthly_ex_gst (str):  Example: 1250.00.
            setup_ex_gst (str):  Example: 0.00.
     """

    quote_id: str
    class_of_service: GetEnterpriseEthernetPriceResponse200ResultClassOfService
    bandwidth: GetEnterpriseEthernetPriceResponse200ResultBandwidth
    term: GetEnterpriseEthernetPriceResponse200ResultTerm
    product_sku: str
    product_name: str
    currency: GetEnterpriseEthernetPriceResponse200ResultCurrency
    monthly_ex_gst: str
    setup_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        quote_id = self.quote_id

        class_of_service: str = self.class_of_service

        bandwidth: int = self.bandwidth

        term: int = self.term

        product_sku = self.product_sku

        product_name = self.product_name

        currency: str = self.currency

        monthly_ex_gst = self.monthly_ex_gst

        setup_ex_gst = self.setup_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "quoteId": quote_id,
            "classOfService": class_of_service,
            "bandwidth": bandwidth,
            "term": term,
            "productSku": product_sku,
            "productName": product_name,
            "currency": currency,
            "monthlyExGst": monthly_ex_gst,
            "setupExGst": setup_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quote_id = d.pop("quoteId")

        class_of_service = check_get_enterprise_ethernet_price_response_200_result_class_of_service(d.pop("classOfService"))




        bandwidth = check_get_enterprise_ethernet_price_response_200_result_bandwidth(d.pop("bandwidth"))




        term = check_get_enterprise_ethernet_price_response_200_result_term(d.pop("term"))




        product_sku = d.pop("productSku")

        product_name = d.pop("productName")

        currency = check_get_enterprise_ethernet_price_response_200_result_currency(d.pop("currency"))




        monthly_ex_gst = d.pop("monthlyExGst")

        setup_ex_gst = d.pop("setupExGst")

        get_enterprise_ethernet_price_response_200_result = cls(
            quote_id=quote_id,
            class_of_service=class_of_service,
            bandwidth=bandwidth,
            term=term,
            product_sku=product_sku,
            product_name=product_name,
            currency=currency,
            monthly_ex_gst=monthly_ex_gst,
            setup_ex_gst=setup_ex_gst,
        )


        get_enterprise_ethernet_price_response_200_result.additional_properties = d
        return get_enterprise_ethernet_price_response_200_result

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
