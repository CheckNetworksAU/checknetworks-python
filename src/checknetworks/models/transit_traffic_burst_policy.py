from typing import Literal

TransitTrafficBurstPolicy = Literal['burst_95th', 'none']

TRANSIT_TRAFFIC_BURST_POLICY_VALUES: set[TransitTrafficBurstPolicy] = { 'burst_95th', 'none',  }

def check_transit_traffic_burst_policy(value: str) -> TransitTrafficBurstPolicy:
    if value in TRANSIT_TRAFFIC_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_TRAFFIC_BURST_POLICY_VALUES!r}")
