from typing import Literal

BillingPaymentStatus = Literal['applied', 'reversed']

BILLING_PAYMENT_STATUS_VALUES: set[BillingPaymentStatus] = { 'applied', 'reversed',  }

def check_billing_payment_status(value: str) -> BillingPaymentStatus:
    if value in BILLING_PAYMENT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_PAYMENT_STATUS_VALUES!r}")
