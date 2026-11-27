from typing import Literal

EndUserChargeStatus = Literal['Active', 'Ended', 'Invoiced', 'Not Yet Invoiced', 'Scheduled']

END_USER_CHARGE_STATUS_VALUES: set[EndUserChargeStatus] = { 'Active', 'Ended', 'Invoiced', 'Not Yet Invoiced', 'Scheduled',  }

def check_end_user_charge_status(value: str) -> EndUserChargeStatus:
    if value in END_USER_CHARGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CHARGE_STATUS_VALUES!r}")
