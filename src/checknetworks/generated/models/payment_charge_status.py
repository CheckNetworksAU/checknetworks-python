from typing import Literal

PaymentChargeStatus = Literal['errored', 'failed', 'initiated', 'pending', 'reversed', 'succeeded']

PAYMENT_CHARGE_STATUS_VALUES: set[PaymentChargeStatus] = { 'errored', 'failed', 'initiated', 'pending', 'reversed', 'succeeded',  }

def check_payment_charge_status(value: str) -> PaymentChargeStatus:
    if value in PAYMENT_CHARGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_CHARGE_STATUS_VALUES!r}")
