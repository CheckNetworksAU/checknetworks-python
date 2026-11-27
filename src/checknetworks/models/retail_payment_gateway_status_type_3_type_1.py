from typing import Literal

RetailPaymentGatewayStatusType3Type1 = Literal['disabled', 'unverified', 'verified']

RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_3_TYPE_1_VALUES: set[RetailPaymentGatewayStatusType3Type1] = { 'disabled', 'unverified', 'verified',  }

def check_retail_payment_gateway_status_type_3_type_1(value: str) -> RetailPaymentGatewayStatusType3Type1:
    if value in RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_GATEWAY_STATUS_TYPE_3_TYPE_1_VALUES!r}")
