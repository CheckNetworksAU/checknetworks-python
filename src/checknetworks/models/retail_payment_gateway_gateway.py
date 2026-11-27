from typing import Literal

RetailPaymentGatewayGateway = Literal['gocardless', 'square', 'stripe']

RETAIL_PAYMENT_GATEWAY_GATEWAY_VALUES: set[RetailPaymentGatewayGateway] = { 'gocardless', 'square', 'stripe',  }

def check_retail_payment_gateway_gateway(value: str) -> RetailPaymentGatewayGateway:
    if value in RETAIL_PAYMENT_GATEWAY_GATEWAY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_GATEWAY_VALUES!r}")
