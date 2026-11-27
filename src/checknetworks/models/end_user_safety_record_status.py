from typing import Literal

EndUserSafetyRecordStatus = Literal['active', 'closed']

END_USER_SAFETY_RECORD_STATUS_VALUES: set[EndUserSafetyRecordStatus] = { 'active', 'closed',  }

def check_end_user_safety_record_status(value: str) -> EndUserSafetyRecordStatus:
    if value in END_USER_SAFETY_RECORD_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_STATUS_VALUES!r}")
