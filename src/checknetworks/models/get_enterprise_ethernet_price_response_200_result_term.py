from typing import Literal

GetEnterpriseEthernetPriceResponse200ResultTerm = Literal[24, 36]

GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_TERM_VALUES: set[GetEnterpriseEthernetPriceResponse200ResultTerm] = { 24, 36,  }

def check_get_enterprise_ethernet_price_response_200_result_term(value: int) -> GetEnterpriseEthernetPriceResponse200ResultTerm:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_TERM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_TERM_VALUES!r}")
