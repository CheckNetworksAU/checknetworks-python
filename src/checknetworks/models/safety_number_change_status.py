from typing import Literal

SafetyNumberChangeStatus = Literal['completed', 'failed', 'pending']

SAFETY_NUMBER_CHANGE_STATUS_VALUES: set[SafetyNumberChangeStatus] = { 'completed', 'failed', 'pending',  }

def check_safety_number_change_status(value: str) -> SafetyNumberChangeStatus:
    if value in SAFETY_NUMBER_CHANGE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SAFETY_NUMBER_CHANGE_STATUS_VALUES!r}")
