from typing import Literal

OriginationRequestStatus = Literal['approved', 'pending', 'rejected', 'withdrawn']

ORIGINATION_REQUEST_STATUS_VALUES: set[OriginationRequestStatus] = { 'approved', 'pending', 'rejected', 'withdrawn',  }

def check_origination_request_status(value: str) -> OriginationRequestStatus:
    if value in ORIGINATION_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORIGINATION_REQUEST_STATUS_VALUES!r}")
