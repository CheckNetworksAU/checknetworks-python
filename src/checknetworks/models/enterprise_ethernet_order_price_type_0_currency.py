from typing import Literal

EnterpriseEthernetOrderPriceType0Currency = Literal['AUD']

ENTERPRISE_ETHERNET_ORDER_PRICE_TYPE_0_CURRENCY_VALUES: set[EnterpriseEthernetOrderPriceType0Currency] = { 'AUD',  }

def check_enterprise_ethernet_order_price_type_0_currency(value: str) -> EnterpriseEthernetOrderPriceType0Currency:
    if value in ENTERPRISE_ETHERNET_ORDER_PRICE_TYPE_0_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_PRICE_TYPE_0_CURRENCY_VALUES!r}")
