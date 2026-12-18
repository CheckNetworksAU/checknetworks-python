from typing import Literal

OriginationRequestType = Literal['block', 'externalOrigination']

ORIGINATION_REQUEST_TYPE_VALUES: set[OriginationRequestType] = { 'block', 'externalOrigination',  }

def check_origination_request_type(value: str) -> OriginationRequestType:
    if value in ORIGINATION_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORIGINATION_REQUEST_TYPE_VALUES!r}")
