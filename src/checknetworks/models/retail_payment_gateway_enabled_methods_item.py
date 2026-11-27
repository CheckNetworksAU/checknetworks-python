from typing import Literal

RetailPaymentGatewayEnabledMethodsItem = Literal['card', 'direct_debit']

RETAIL_PAYMENT_GATEWAY_ENABLED_METHODS_ITEM_VALUES: set[RetailPaymentGatewayEnabledMethodsItem] = { 'card', 'direct_debit',  }

def check_retail_payment_gateway_enabled_methods_item(value: str) -> RetailPaymentGatewayEnabledMethodsItem:
    if value in RETAIL_PAYMENT_GATEWAY_ENABLED_METHODS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_ENABLED_METHODS_ITEM_VALUES!r}")
