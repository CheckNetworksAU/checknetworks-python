from typing import Literal

AddEndUserChargeBodyKind = Literal['once_off', 'recurring']

ADD_END_USER_CHARGE_BODY_KIND_VALUES: set[AddEndUserChargeBodyKind] = { 'once_off', 'recurring',  }

def check_add_end_user_charge_body_kind(value: str) -> AddEndUserChargeBodyKind:
    if value in ADD_END_USER_CHARGE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ADD_END_USER_CHARGE_BODY_KIND_VALUES!r}")
