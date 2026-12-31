from typing import Literal

HardshipCaseStatus = Literal['active', 'cancelled', 'completed', 'declined', 'offered', 'proposed']

HARDSHIP_CASE_STATUS_VALUES: set[HardshipCaseStatus] = { 'active', 'cancelled', 'completed', 'declined', 'offered', 'proposed',  }

def check_hardship_case_status(value: str) -> HardshipCaseStatus:
    if value in HARDSHIP_CASE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CASE_STATUS_VALUES!r}")
