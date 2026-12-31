from typing import Literal

OriginationRequestSource = Literal['api', 'end_user', 'portal', 'staff']

ORIGINATION_REQUEST_SOURCE_VALUES: set[OriginationRequestSource] = { 'api', 'end_user', 'portal', 'staff',  }

def check_origination_request_source(value: str) -> OriginationRequestSource:
    if value in ORIGINATION_REQUEST_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORIGINATION_REQUEST_SOURCE_VALUES!r}")
