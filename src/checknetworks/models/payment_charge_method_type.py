from typing import Literal

PaymentChargeMethodType = Literal['card', 'direct_debit']

PAYMENT_CHARGE_METHOD_TYPE_VALUES: set[PaymentChargeMethodType] = { 'card', 'direct_debit',  }

def check_payment_charge_method_type(value: str) -> PaymentChargeMethodType:
    if value in PAYMENT_CHARGE_METHOD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAYMENT_CHARGE_METHOD_TYPE_VALUES!r}")
