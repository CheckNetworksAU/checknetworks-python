from typing import Literal

ColocationVisitStatus = Literal['approved', 'declined', 'requested', 'withdrawn']

COLOCATION_VISIT_STATUS_VALUES: set[ColocationVisitStatus] = { 'approved', 'declined', 'requested', 'withdrawn',  }

def check_colocation_visit_status(value: str) -> ColocationVisitStatus:
    if value in COLOCATION_VISIT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COLOCATION_VISIT_STATUS_VALUES!r}")
