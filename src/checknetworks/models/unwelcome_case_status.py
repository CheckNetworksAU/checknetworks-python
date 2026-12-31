from typing import Literal

UnwelcomeCaseStatus = Literal['closed', 'open']

UNWELCOME_CASE_STATUS_VALUES: set[UnwelcomeCaseStatus] = { 'closed', 'open',  }

def check_unwelcome_case_status(value: str) -> UnwelcomeCaseStatus:
    if value in UNWELCOME_CASE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_STATUS_VALUES!r}")
