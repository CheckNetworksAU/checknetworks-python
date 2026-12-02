from typing import Literal

TransitServiceBurstPolicy = Literal['burst_95th', 'none']

TRANSIT_SERVICE_BURST_POLICY_VALUES: set[TransitServiceBurstPolicy] = { 'burst_95th', 'none',  }

def check_transit_service_burst_policy(value: str) -> TransitServiceBurstPolicy:
    if value in TRANSIT_SERVICE_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_SERVICE_BURST_POLICY_VALUES!r}")
