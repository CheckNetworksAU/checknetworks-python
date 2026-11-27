from typing import Literal

RetailPaymentGatewaySupportedMethodsItem = Literal['card', 'direct_debit']

RETAIL_PAYMENT_GATEWAY_SUPPORTED_METHODS_ITEM_VALUES: set[RetailPaymentGatewaySupportedMethodsItem] = { 'card', 'direct_debit',  }

def check_retail_payment_gateway_supported_methods_item(value: str) -> RetailPaymentGatewaySupportedMethodsItem:
    if value in RETAIL_PAYMENT_GATEWAY_SUPPORTED_METHODS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_SUPPORTED_METHODS_ITEM_VALUES!r}")
