from typing import Literal

RetailPaymentGatewayStatusType1 = Literal['disabled', 'unverified', 'verified']

RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_1_VALUES: set[RetailPaymentGatewayStatusType1] = { 'disabled', 'unverified', 'verified',  }

def check_retail_payment_gateway_status_type_1(value: str) -> RetailPaymentGatewayStatusType1:
    if value in RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_1_VALUES!r}")
