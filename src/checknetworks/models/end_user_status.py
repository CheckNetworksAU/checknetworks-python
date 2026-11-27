from typing import Literal

EndUserStatus = Literal['active', 'archived', 'suspended']

END_USER_STATUS_VALUES: set[EndUserStatus] = { 'active', 'archived', 'suspended',  }

def check_end_user_status(value: str) -> EndUserStatus:
    if value in END_USER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_STATUS_VALUES!r}")
