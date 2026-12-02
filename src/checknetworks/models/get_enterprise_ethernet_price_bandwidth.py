from typing import Literal

GetEnterpriseEthernetPriceBandwidth = Literal[250, 500, 1000]

GET_ENTERPRISE_ETHERNET_PRICE_BANDWIDTH_VALUES: set[GetEnterpriseEthernetPriceBandwidth] = { 250, 500, 1000,  }

def check_get_enterprise_ethernet_price_bandwidth(value: int) -> GetEnterpriseEthernetPriceBandwidth:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_BANDWIDTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_BANDWIDTH_VALUES!r}")
