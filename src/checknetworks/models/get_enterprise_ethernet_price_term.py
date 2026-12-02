from typing import Literal

GetEnterpriseEthernetPriceTerm = Literal[24, 36]

GET_ENTERPRISE_ETHERNET_PRICE_TERM_VALUES: set[GetEnterpriseEthernetPriceTerm] = { 24, 36,  }

def check_get_enterprise_ethernet_price_term(value: int) -> GetEnterpriseEthernetPriceTerm:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_TERM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_TERM_VALUES!r}")
