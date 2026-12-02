from typing import Literal

CreateTransitOrderBodyBurstPolicy = Literal['burst_95th', 'none']

CREATE_TRANSIT_ORDER_BODY_BURST_POLICY_VALUES: set[CreateTransitOrderBodyBurstPolicy] = { 'burst_95th', 'none',  }

def check_create_transit_order_body_burst_policy(value: str) -> CreateTransitOrderBodyBurstPolicy:
    if value in CREATE_TRANSIT_ORDER_BODY_BURST_POLICY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRANSIT_ORDER_BODY_BURST_POLICY_VALUES!r}")
