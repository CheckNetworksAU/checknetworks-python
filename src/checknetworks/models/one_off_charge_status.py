from typing import Literal

OneOffChargeStatus = Literal['cancelled', 'invoiced', 'pending']

ONE_OFF_CHARGE_STATUS_VALUES: set[OneOffChargeStatus] = { 'cancelled', 'invoiced', 'pending',  }

def check_one_off_charge_status(value: str) -> OneOffChargeStatus:
    if value in ONE_OFF_CHARGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ONE_OFF_CHARGE_STATUS_VALUES!r}")
