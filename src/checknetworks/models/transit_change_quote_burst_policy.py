from typing import Literal

TransitChangeQuoteBurstPolicy = Literal['burst_95th', 'none']

TRANSIT_CHANGE_QUOTE_BURST_POLICY_VALUES: set[TransitChangeQuoteBurstPolicy] = { 'burst_95th', 'none',  }

def check_transit_change_quote_burst_policy(value: str) -> TransitChangeQuoteBurstPolicy:
    if value in TRANSIT_CHANGE_QUOTE_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_CHANGE_QUOTE_BURST_POLICY_VALUES!r}")
