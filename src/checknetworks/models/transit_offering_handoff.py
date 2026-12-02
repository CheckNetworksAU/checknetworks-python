from typing import Literal

TransitOfferingHandoff = Literal['local', 'vll', 'xc']

TRANSIT_OFFERING_HANDOFF_VALUES: set[TransitOfferingHandoff] = { 'local', 'vll', 'xc',  }

def check_transit_offering_handoff(value: str) -> TransitOfferingHandoff:
    if value in TRANSIT_OFFERING_HANDOFF_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_OFFERING_HANDOFF_VALUES!r}")
