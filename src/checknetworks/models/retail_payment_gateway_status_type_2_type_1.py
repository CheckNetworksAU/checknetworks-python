from typing import Literal

RetailPaymentGatewayStatusType2Type1 = Literal['disabled', 'unverified', 'verified']

RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_2_TYPE_1_VALUES: set[RetailPaymentGatewayStatusType2Type1] = { 'disabled', 'unverified', 'verified',  }

def check_retail_payment_gateway_status_type_2_type_1(value: str) -> RetailPaymentGatewayStatusType2Type1:
    if value in RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_2_TYPE_1_VALUES!r}")
