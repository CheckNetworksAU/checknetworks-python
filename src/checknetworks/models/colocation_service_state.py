from typing import Literal

ColocationServiceState = Literal['active', 'decommissioned', 'pending', 'suspended']

COLOCATION_SERVICE_STATE_VALUES: set[ColocationServiceState] = { 'active', 'decommissioned', 'pending', 'suspended',  }

def check_colocation_service_state(value: str) -> ColocationServiceState:
    if value in COLOCATION_SERVICE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COLOCATION_SERVICE_STATE_VALUES!r}")
