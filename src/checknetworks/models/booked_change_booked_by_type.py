from typing import Literal

BookedChangeBookedByType = Literal['apiKey', 'checkNetworks', 'system', 'user']

BOOKED_CHANGE_BOOKED_BY_TYPE_VALUES: set[BookedChangeBookedByType] = { 'apiKey', 'checkNetworks', 'system', 'user',  }

def check_booked_change_booked_by_type(value: str) -> BookedChangeBookedByType:
    if value in BOOKED_CHANGE_BOOKED_BY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOOKED_CHANGE_BOOKED_BY_TYPE_VALUES!r}")
