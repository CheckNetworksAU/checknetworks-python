from typing import Literal

EndUserChargeKind = Literal['once_off', 'recurring']

END_USER_CHARGE_KIND_VALUES: set[EndUserChargeKind] = { 'once_off', 'recurring',  }

def check_end_user_charge_kind(value: str) -> EndUserChargeKind:
    if value in END_USER_CHARGE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CHARGE_KIND_VALUES!r}")
