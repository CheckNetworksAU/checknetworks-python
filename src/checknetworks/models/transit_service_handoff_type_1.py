from typing import Literal

TransitServiceHandoffType1 = Literal['local', 'vll', 'xc']

TRANSIT_SERVICE_HANDOFF_TYPE_1_VALUES: set[TransitServiceHandoffType1] = { 'local', 'vll', 'xc',  }

def check_transit_service_handoff_type_1(value: str) -> TransitServiceHandoffType1:
    if value in TRANSIT_SERVICE_HANDOFF_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_HANDOFF_TYPE_1_VALUES!r}")
