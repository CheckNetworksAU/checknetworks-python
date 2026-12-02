from typing import Literal

GetEnterpriseEthernetPriceResponse200ResultBandwidth = Literal[250, 500, 1000]

GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_BANDWIDTH_VALUES: set[GetEnterpriseEthernetPriceResponse200ResultBandwidth] = { 250, 500, 1000,  }

def check_get_enterprise_ethernet_price_response_200_result_bandwidth(value: int) -> GetEnterpriseEthernetPriceResponse200ResultBandwidth:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_BANDWIDTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_BANDWIDTH_VALUES!r}")
