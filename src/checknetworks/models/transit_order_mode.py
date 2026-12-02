from typing import Literal

TransitOrderMode = Literal['bgp', 'static']

TRANSIT_ORDER_MODE_VALUES: set[TransitOrderMode] = { 'bgp', 'static',  }

def check_transit_order_mode(value: str) -> TransitOrderMode:
    if value in TRANSIT_ORDER_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_MODE_VALUES!r}")
