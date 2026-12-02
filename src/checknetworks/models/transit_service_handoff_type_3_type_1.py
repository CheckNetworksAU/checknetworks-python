from typing import Literal

TransitServiceHandoffType3Type1 = Literal['local', 'vll', 'xc']

TRANSIT_SERVICE_HANDOFF_TYPE_3_TYPE_1_VALUES: set[TransitServiceHandoffType3Type1] = { 'local', 'vll', 'xc',  }

def check_transit_service_handoff_type_3_type_1(value: str) -> TransitServiceHandoffType3Type1:
    if value in TRANSIT_SERVICE_HANDOFF_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_HANDOFF_TYPE_3_TYPE_1_VALUES!r}")
