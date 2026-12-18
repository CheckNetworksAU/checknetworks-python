from typing import Literal

Status = Literal['approved', 'declined', 'requested', 'withdrawn']

STATUS_VALUES: set[Status] = { 'approved', 'declined', 'requested', 'withdrawn',  }

def check_status(value: str) -> Status:
    if value in STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STATUS_VALUES!r}")
