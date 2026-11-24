from typing import Literal

RetailPaymentType = Literal['retail_payment']

RETAIL_PAYMENT_TYPE_VALUES: set[RetailPaymentType] = { 'retail_payment',  }

def check_retail_payment_type(value: str) -> RetailPaymentType:
    if value in RETAIL_PAYMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_TYPE_VALUES!r}")
