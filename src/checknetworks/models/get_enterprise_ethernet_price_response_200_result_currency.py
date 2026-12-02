from typing import Literal

GetEnterpriseEthernetPriceResponse200ResultCurrency = Literal['AUD']

GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CURRENCY_VALUES: set[GetEnterpriseEthernetPriceResponse200ResultCurrency] = { 'AUD',  }

def check_get_enterprise_ethernet_price_response_200_result_currency(value: str) -> GetEnterpriseEthernetPriceResponse200ResultCurrency:
    if value in GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ENTERPRISE_ETHERNET_PRICE_RESPONSE_200_RESULT_CURRENCY_VALUES!r}")
