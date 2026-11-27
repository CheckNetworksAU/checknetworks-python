from typing import Literal

BookedChangeServiceType = Literal['data', 'voice']

BOOKED_CHANGE_SERVICE_TYPE_VALUES: set[BookedChangeServiceType] = { 'data', 'voice',  }

def check_booked_change_service_type(value: str) -> BookedChangeServiceType:
    if value in BOOKED_CHANGE_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_SERVICE_TYPE_VALUES!r}")
