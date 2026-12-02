from typing import Literal

TransitServiceState = Literal['cancelled', 'cancelling', 'failed', 'live', 'ordered', 'pending_change', 'provisioning', 'quoting', 'suspended']

TRANSIT_SERVICE_STATE_VALUES: set[TransitServiceState] = { 'cancelled', 'cancelling', 'failed', 'live', 'ordered', 'pending_change', 'provisioning', 'quoting', 'suspended',  }

def check_transit_service_state(value: str) -> TransitServiceState:
    if value in TRANSIT_SERVICE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_STATE_VALUES!r}")
