from typing import Literal

ErrorErrorChargePeriod = Literal['month']

ERROR_ERROR_CHARGE_PERIOD_VALUES: set[ErrorErrorChargePeriod] = { 'month',  }

def check_error_error_charge_period(value: str) -> ErrorErrorChargePeriod:
    if value in ERROR_ERROR_CHARGE_PERIOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ERROR_ERROR_CHARGE_PERIOD_VALUES!r}")
