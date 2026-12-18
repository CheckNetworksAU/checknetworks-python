from typing import Literal

ChangeTransitServiceBodyBurstPolicy = Literal['burst_95th', 'none']

CHANGE_TRANSIT_SERVICE_BODY_BURST_POLICY_VALUES: set[ChangeTransitServiceBodyBurstPolicy] = { 'burst_95th', 'none',  }

def check_change_transit_service_body_burst_policy(value: str) -> ChangeTransitServiceBodyBurstPolicy:
    if value in CHANGE_TRANSIT_SERVICE_BODY_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANGE_TRANSIT_SERVICE_BODY_BURST_POLICY_VALUES!r}")
