from typing import Literal

TransitServiceMode = Literal['bgp', 'static']

TRANSIT_SERVICE_MODE_VALUES: set[TransitServiceMode] = { 'bgp', 'static',  }

def check_transit_service_mode(value: str) -> TransitServiceMode:
    if value in TRANSIT_SERVICE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_MODE_VALUES!r}")
