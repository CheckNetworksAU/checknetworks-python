from typing import Literal

TransitServiceHandoff = Literal['local', 'vll', 'xc']

TRANSIT_SERVICE_HANDOFF_VALUES: set[TransitServiceHandoff] = { 'local', 'vll', 'xc',  }

def check_transit_service_handoff(value: str) -> TransitServiceHandoff:
    if value in TRANSIT_SERVICE_HANDOFF_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_HANDOFF_VALUES!r}")
