from typing import Literal

BillingPaymentType = Literal['payment']

BILLING_PAYMENT_TYPE_VALUES: set[BillingPaymentType] = { 'payment',  }

def check_billing_payment_type(value: str) -> BillingPaymentType:
    if value in BILLING_PAYMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_PAYMENT_TYPE_VALUES!r}")
