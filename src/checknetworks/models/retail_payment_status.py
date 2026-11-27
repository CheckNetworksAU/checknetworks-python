from typing import Literal

RetailPaymentStatus = Literal['applied', 'reversed']

RETAIL_PAYMENT_STATUS_VALUES: set[RetailPaymentStatus] = { 'applied', 'reversed',  }

def check_retail_payment_status(value: str) -> RetailPaymentStatus:
    if value in RETAIL_PAYMENT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PAYMENT_STATUS_VALUES!r}")
