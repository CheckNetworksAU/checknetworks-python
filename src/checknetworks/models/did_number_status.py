from typing import Literal

DidNumberStatus = Literal['active', 'cancelled', 'releasing', 'suspended']

DID_NUMBER_STATUS_VALUES: set[DidNumberStatus] = { 'active', 'cancelled', 'releasing', 'suspended',  }

def check_did_number_status(value: str) -> DidNumberStatus:
    if value in DID_NUMBER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_STATUS_VALUES!r}")
