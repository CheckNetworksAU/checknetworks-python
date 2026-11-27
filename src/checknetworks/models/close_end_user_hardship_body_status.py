from typing import Literal

CloseEndUserHardshipBodyStatus = Literal['cancelled', 'completed', 'declined']

CLOSE_END_USER_HARDSHIP_BODY_STATUS_VALUES: set[CloseEndUserHardshipBodyStatus] = { 'cancelled', 'completed', 'declined',  }

def check_close_end_user_hardship_body_status(value: str) -> CloseEndUserHardshipBodyStatus:
    if value in CLOSE_END_USER_HARDSHIP_BODY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CLOSE_END_USER_HARDSHIP_BODY_STATUS_VALUES!r}")
