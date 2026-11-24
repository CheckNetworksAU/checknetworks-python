from typing import Literal

OutagesType = Literal['AVC', 'OVC', 'POI']

OUTAGES_TYPE_VALUES: set[OutagesType] = { 'AVC', 'OVC', 'POI',  }

def check_outages_type(value: str) -> OutagesType:
    if value in OUTAGES_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGES_TYPE_VALUES!r}")
