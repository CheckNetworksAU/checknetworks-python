from typing import Literal

TransitOrderBurstPolicy = Literal['burst_95th', 'none']

TRANSIT_ORDER_BURST_POLICY_VALUES: set[TransitOrderBurstPolicy] = { 'burst_95th', 'none',  }

def check_transit_order_burst_policy(value: str) -> TransitOrderBurstPolicy:
    if value in TRANSIT_ORDER_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_BURST_POLICY_VALUES!r}")
