from typing import Literal

ChangeEndUserChargeBodyBilling = Literal['later', 'start']

CHANGE_END_USER_CHARGE_BODY_BILLING_VALUES: set[ChangeEndUserChargeBodyBilling] = { 'later', 'start',  }

def check_change_end_user_charge_body_billing(value: str) -> ChangeEndUserChargeBodyBilling:
    if value in CHANGE_END_USER_CHARGE_BODY_BILLING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANGE_END_USER_CHARGE_BODY_BILLING_VALUES!r}")
