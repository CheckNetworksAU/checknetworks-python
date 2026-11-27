from typing import Literal

OpenEndUserHardshipBodyStatus = Literal['active', 'proposed']

OPEN_END_USER_HARDSHIP_BODY_STATUS_VALUES: set[OpenEndUserHardshipBodyStatus] = { 'active', 'proposed',  }

def check_open_end_user_hardship_body_status(value: str) -> OpenEndUserHardshipBodyStatus:
    if value in OPEN_END_USER_HARDSHIP_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPEN_END_USER_HARDSHIP_BODY_STATUS_VALUES!r}")
